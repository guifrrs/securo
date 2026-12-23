"""A backup reads every table from one moment, on PostgreSQL (#2578).

The export reads one table at a time. A split transaction saved between the read
of the transactions and the read of the category lines must be either wholly in
the archive or wholly out of it, never the line without its transaction.
"""

import io
import json
import zipfile
from decimal import Decimal

import pytest
from sqlalchemy import select

from app.core.app_clock import app_today
from app.models.account import Account
from app.models.category import Category
from app.models.transaction import Transaction
from app.models.transaction_category_line import TransactionCategoryLine
from app.services import backup_service

pytestmark = pytest.mark.asyncio


@pytest.fixture
def clean_db(postgres_sessions):
    """Replaces the SQLite cleanup: each test gets a fresh PostgreSQL schema."""


@pytest.fixture
async def session(postgres_sessions):
    async with postgres_sessions() as session:
        yield session
        await session.rollback()


def _transaction(user, workspace, account, type_: str) -> Transaction:
    day = app_today()
    return Transaction(
        user_id=user.id, workspace_id=workspace.id, account_id=account.id,
        description=f"Shared dinner {type_}", amount=Decimal("80"), currency="USD",
        date=day, effective_date=day, type=type_, source="manual", status="posted",
    )


def _read(archive: bytes, name: str) -> list[dict]:
    with zipfile.ZipFile(io.BytesIO(archive)) as zf:
        return json.loads(zf.read(f"{name}.json"))


async def test_a_line_saved_during_the_backup_does_not_outrun_its_transaction(
    session, postgres_sessions, test_user, test_workspace, monkeypatch
):
    account = Account(
        user_id=test_user.id, workspace_id=test_workspace.id, name="Checking",
        type="checking", balance=0, currency="USD",
    )
    session.add(account)
    await session.flush()
    expense = _transaction(test_user, test_workspace, account, "debit")
    category = Category(
        user_id=test_user.id, workspace_id=test_workspace.id, name="Dinner",
        icon="circle", color="#000000",
    )
    session.add_all([expense, category])
    await session.commit()

    fetch = backup_service._fetch_entity_rows
    saved: list = []

    async def fetch_then_split(read_session, name, workspace_id):
        rows = await fetch(read_session, name, workspace_id)
        if name == "transactions":
            # A split credit is saved between the two reads.
            async with postgres_sessions() as other:
                credit = _transaction(test_user, test_workspace, account, "credit")
                other.add(credit)
                await other.flush()
                other.add(
                    TransactionCategoryLine(
                        workspace_id=test_workspace.id, transaction_id=credit.id,
                        category_id=category.id, amount=Decimal("80"), position=0,
                    )
                )
                await other.commit()
                saved.append(credit.id)
        return rows

    monkeypatch.setattr(backup_service, "_fetch_entity_rows", fetch_then_split)
    # A request has already read (its user, its workspace) when the backup
    # starts; the snapshot must still begin a transaction of its own.
    await session.scalar(select(Account.id).where(Account.id == account.id))
    assert session.in_transaction()
    archive = await backup_service.build_backup_zip(session, test_workspace)

    assert saved, "the concurrent line was never saved"
    transaction_ids = {row["id"] for row in _read(archive, "transactions")}
    lines = _read(archive, "transaction_category_lines")
    assert transaction_ids == {str(expense.id)}
    assert lines == []

    # The snapshot is over: the caller's session reads what is committed now.
    line_id = await session.scalar(
        select(TransactionCategoryLine.id).where(
            TransactionCategoryLine.workspace_id == test_workspace.id
        )
    )
    assert line_id is not None


async def test_the_backup_commits_what_the_caller_had_open_before_reading(
    session, test_user, test_workspace
):
    """The isolation is chosen as a transaction begins, so the caller's own
    transaction ends first, and its work is kept."""
    account = Account(
        user_id=test_user.id, workspace_id=test_workspace.id, name="Savings",
        type="savings", balance=0, currency="USD",
    )
    session.add(account)
    await session.flush()

    archive = await backup_service.build_backup_zip(session, test_workspace)

    assert str(account.id) in {row["id"] for row in _read(archive, "accounts")}
    await session.rollback()
    assert await session.get(Account, account.id) is not None


async def test_a_stored_backup_writes_its_schedule_after_the_read_only_snapshot(
    session, test_workspace, tmp_path, monkeypatch
):
    """The snapshot is read only; the stored backup then records its run, which
    fails if that setting outlived the snapshot."""
    monkeypatch.setattr(backup_service, "BACKUP_STORAGE_PATH", tmp_path)

    item = await backup_service.create_stored_backup(
        session, test_workspace, update_schedule=True
    )

    assert (tmp_path / item.filename).exists()
    config = await backup_service.get_backup_config(session, test_workspace.id)
    assert config.last_run_at is not None
