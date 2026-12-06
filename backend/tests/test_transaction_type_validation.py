"""A transaction's type is debit or credit, nothing else.

The API took any string, so "expense" or "banana" was stored. Such a row
counted as an outflow in the balance but in no income or expense total, and
once linked to a refund it broke reports and budgets with a KeyError.
"""

import uuid
from datetime import date
from decimal import Decimal

import pytest
from sqlalchemy import func, select

import mcp_server.tools  # noqa: F401 -- registers the MCP handlers
from app.models.transaction import Transaction
from mcp_server.auth import CallContext
from mcp_server.registry import REGISTRY

INVALID_TYPES = ["expense", "income", "", "banana"]


def _payload(account_id, type_):
    return {
        "account_id": str(account_id),
        "description": "Lunch",
        "amount": "10.00",
        "date": str(date(2026, 1, 15)),
        "type": type_,
    }


@pytest.mark.asyncio
@pytest.mark.parametrize("type_", INVALID_TYPES)
async def test_create_refuses_a_type_other_than_debit_or_credit(
    client, auth_headers, test_account, type_
):
    response = await client.post(
        "/api/transactions", json=_payload(test_account.id, type_), headers=auth_headers
    )

    assert response.status_code == 422


@pytest.mark.asyncio
@pytest.mark.parametrize("type_", INVALID_TYPES)
async def test_update_refuses_a_type_other_than_debit_or_credit(
    client, auth_headers, test_account, type_
):
    created = await client.post(
        "/api/transactions", json=_payload(test_account.id, "debit"), headers=auth_headers
    )
    assert created.status_code == 201

    response = await client.patch(
        f"/api/transactions/{created.json()['id']}",
        json={"type": type_},
        headers=auth_headers,
    )

    assert response.status_code == 422


@pytest.mark.asyncio
@pytest.mark.parametrize("type_", ["debit", "credit"])
async def test_create_accepts_debit_and_credit(client, auth_headers, test_account, type_):
    response = await client.post(
        "/api/transactions", json=_payload(test_account.id, type_), headers=auth_headers
    )

    assert response.status_code == 201
    assert response.json()["type"] == type_


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "tool", ["propose_create_transaction", "propose_create_recurring_transaction"]
)
async def test_mcp_proposals_refuse_a_type_other_than_debit_or_credit(
    session, test_user, test_account, tool
):
    result = await REGISTRY[tool].handler(
        session=session, ctx=CallContext(user_id=test_user.id, external=True),
        description="Lunch", amount=10, type="expense", account_id=str(test_account.id),
        apply=True,
        **({"frequency": "monthly", "day_of_month": 5} if "recurring" in tool else {}),
    )

    assert result == {"error": "type must be 'debit' or 'credit'"}


def _stored_row(test_user, test_workspace, test_account, type_, amount):
    return Transaction(
        id=uuid.uuid4(), user_id=test_user.id, workspace_id=test_workspace.id,
        account_id=test_account.id, description="Row", amount=Decimal(amount),
        currency=test_account.currency, date=date(2026, 1, 15), type=type_,
        source="manual",
    )


def _recurring_payload(account_id, type_):
    return {
        "account_id": str(account_id),
        "description": "Rent",
        "amount": "1000.00",
        "frequency": "monthly",
        "start_date": str(date(2026, 1, 5)),
        "type": type_,
    }


@pytest.mark.asyncio
@pytest.mark.parametrize("type_", INVALID_TYPES)
async def test_recurring_create_and_update_refuse_a_type_other_than_debit_or_credit(
    client, auth_headers, test_account, type_
):
    created = await client.post(
        "/api/recurring-transactions",
        json=_recurring_payload(test_account.id, type_),
        headers=auth_headers,
    )
    assert created.status_code == 422, created.text

    valid = await client.post(
        "/api/recurring-transactions",
        json=_recurring_payload(test_account.id, "debit"),
        headers=auth_headers,
    )
    assert valid.status_code == 201, valid.text
    updated = await client.patch(
        f"/api/recurring-transactions/{valid.json()['id']}",
        json={"type": type_},
        headers=auth_headers,
    )
    assert updated.status_code == 422, updated.text


@pytest.mark.asyncio
@pytest.mark.parametrize("type_", INVALID_TYPES)
async def test_import_confirm_refuses_a_type_other_than_debit_or_credit(
    client, session, auth_headers, test_account, type_
):
    response = await client.post(
        "/api/transactions/import",
        json={
            "account_id": str(test_account.id),
            "transactions": [_payload(test_account.id, type_)],
        },
        headers=auth_headers,
    )

    assert response.status_code == 422, response.text
    assert await session.scalar(select(func.count()).select_from(Transaction)) == 0
