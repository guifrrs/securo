"""What the performance series counts as a gain when values are typed by hand
or stored prices start long after the purchase (fork ADR 0001)."""

import uuid
from datetime import date, timedelta
from decimal import Decimal

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.asset import Asset
from app.models.asset_transaction import AssetTransaction
from app.models.asset_value import AssetValue
from app.models.user import User
from app.schemas.asset import PerformanceMethod
from app.services.portfolio_invested_service import get_invested_capital
from app.services.portfolio_performance_service import get_portfolio_performance_multi

START = date(2026, 1, 1)
END = date(2026, 1, 21)


@pytest.fixture
def add_asset(session: AsyncSession, test_user: User, test_workspace):
    async def add(name: str, method: str, **fields) -> Asset:
        asset = Asset(
            id=uuid.uuid4(),
            user_id=test_user.id,
            workspace_id=test_workspace.id,
            name=name,
            type="investment",
            currency="BRL",
            valuation_method=method,
            ticker=name if method == "market_price" else None,
            **fields,
        )
        session.add(asset)
        await session.flush()
        return asset

    return add


def typed(asset: Asset, when: date, amount: str, is_return: bool = False) -> AssetValue:
    return AssetValue(
        asset_id=asset.id,
        workspace_id=asset.workspace_id,
        amount=Decimal(amount),
        date=when,
        source="manual",
        is_return=is_return,
    )


def priced(asset: Asset, when: date, price: str, quantity: str = "10") -> AssetValue:
    return AssetValue(
        asset_id=asset.id,
        workspace_id=asset.workspace_id,
        amount=Decimal(price) * Decimal(quantity),
        price=Decimal(price),
        date=when,
        source="sync",
    )


def trade(asset: Asset, kind: str, when: date, price: str, quantity: str = "10") -> AssetTransaction:
    return AssetTransaction(
        asset_id=asset.id,
        workspace_id=asset.workspace_id,
        kind=kind,
        quantity=Decimal(quantity),
        price=Decimal(price),
        date=when,
    )


@pytest.fixture
def performance(session: AsyncSession, test_user: User, test_workspace):
    async def read(period: str = "3m", method: PerformanceMethod = "twr"):
        await session.commit()
        return await get_portfolio_performance_multi(
            session, test_workspace.id, test_user.id, "BRL", [], period, end_date=END, method=method
        )

    return read


@pytest.mark.asyncio
@pytest.mark.parametrize("method", ["twr", "mwr"])
@pytest.mark.parametrize("second", ["1500", "400"])
async def test_a_typed_change_is_money_moved(session, add_asset, performance, method, second):
    box = await add_asset("Box", "manual")
    session.add_all([typed(box, START, "1000"), typed(box, END, second)])

    result = await performance(method=method)

    assert result.portfolio_return == pytest.approx(0, abs=1e-6)


@pytest.mark.asyncio
async def test_a_marked_change_is_a_return(session, add_asset, performance):
    box = await add_asset("Box", "manual")
    session.add_all(
        [
            typed(box, START, "1000"),
            typed(box, START + timedelta(days=5), "1500"),
            typed(box, END, "1515", is_return=True),
        ]
    )

    assert (await performance()).portfolio_return == pytest.approx(1.0)


@pytest.mark.asyncio
async def test_a_typed_deposit_counts_as_invested(
    session, add_asset, test_user, test_workspace
):
    test_user.preferences = {**(test_user.preferences or {}), "currency_display": "BRL"}
    box = await add_asset("Box", "manual")
    session.add_all(
        [
            typed(box, START, "1000"),
            typed(box, START + timedelta(days=5), "1500"),
            typed(box, END, "1515", is_return=True),
        ]
    )
    await session.commit()

    points = await get_invested_capital(session, test_workspace.id, test_user.id, end_date=END)

    assert [point["amount"] for point in points] == [1000.0, 1500.0]


@pytest.mark.asyncio
@pytest.mark.parametrize("method", ["twr", "mwr"])
@pytest.mark.parametrize("period", ["3m", "max"])
async def test_the_period_starts_at_the_first_stored_price(
    session, add_asset, performance, period, method
):
    """Bought in 2021 at 50, first priced at 100 and now at 110: 10%, not 120%.
    A holding sold in 2023, before any price was stored, does not move it."""
    old = await add_asset("OLD3", "market_price")
    gone = await add_asset("GONE3", "market_price", sell_date=date(2023, 5, 1))
    session.add_all(
        [
            trade(old, "buy", date(2021, 1, 4), "50"),
            trade(gone, "buy", date(2021, 1, 4), "80"),
            trade(gone, "sell", date(2023, 5, 1), "40"),
            priced(old, START, "100"),
            priced(old, END, "110"),
        ]
    )

    result = await performance(period, method)

    assert result.start_date == START
    assert result.portfolio_return == pytest.approx(10.0, abs=1e-4)


@pytest.mark.asyncio
async def test_an_old_purchase_registered_later_joins_at_its_price(
    session, add_asset, performance
):
    first = await add_asset("AAA3", "market_price")
    late = await add_asset("BBB3", "market_price")
    joined = START + timedelta(days=15)
    session.add_all(
        [
            trade(first, "buy", START, "100"),
            priced(first, START, "100"),
            priced(first, joined, "110"),
            priced(first, END, "110"),
            trade(late, "buy", date(2022, 3, 1), "10"),
            priced(late, joined, "110"),
            # Bought after joining: this trade still counts as money in.
            trade(late, "buy", END, "121"),
            priced(late, END, "121", "20"),
        ]
    )

    result = await performance()

    by_date = {point.date: point.portfolio for point in result.points}
    assert by_date[joined] == pytest.approx(10.0)
    # Half of the book rose 10% after joining: 1.10 * 1.05.
    assert result.portfolio_return == pytest.approx(15.5)


@pytest.mark.asyncio
async def test_a_first_price_stored_today_has_nothing_to_measure_yet(
    session, add_asset, performance
):
    old = await add_asset("OLD3", "market_price")
    session.add_all([trade(old, "buy", date(2021, 1, 4), "50"), priced(old, END, "100")])

    result = await performance("1y")

    assert result.start_date == END
    assert not result.portfolio_return


@pytest.mark.asyncio
async def test_the_route_stores_the_mark(client: AsyncClient, auth_headers, session, add_asset):
    box = await add_asset("Box", "manual")
    await session.commit()
    url = f"/api/assets/{box.id}/values"

    plain = await client.post(url, json={"amount": 10, "date": "2026-01-01"}, headers=auth_headers)
    marked = await client.post(
        url, json={"amount": 12, "date": "2026-01-02", "is_return": True}, headers=auth_headers
    )

    assert (plain.status_code, marked.status_code) == (201, 201)
    listed = (await client.get(url, headers=auth_headers)).json()
    assert [value["is_return"] for value in listed] == [True, False]
