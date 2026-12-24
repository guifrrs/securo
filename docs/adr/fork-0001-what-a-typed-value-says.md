# Fork 0001. A typed value is money moved unless its owner says it is a return

- Status: Accepted
- Date: 2026-12-24
- Origin: this fork; changes the return described in [0065](0065-portfolio-risk-metrics.md)

## Context

The Performance tab read every change in a manually valued asset as a gain or a loss, so a deposit into a savings box raised the portfolio's return. It also valued a market holding at its cost until its first stored price. On an instance that began storing prices years after the purchases, the gain of all those years landed on one day, inside a three-month period.

## Decision

- **The owner says what is a return.** `AssetValue.is_return`, off by default, marks a typed value whose change since the previous one is a gain or a loss. Any other change is money put in or taken out. The invested line follows the same rule.
- **A market holding joins at its first stored price.** When that price came more than a week after the purchase, the holding enters the measured portfolio on that day at that day's value (`_late_arrivals`). The period does not start before the first stored value of the holdings in it.
- **Costs stay where someone typed them.** A manually valued asset with a purchase price still measures its return on that cost, and a purchase registered within a week keeps its own price.

## Consequences

- A period can be shorter than the one asked for. The tab shows the date it starts from.
- Values typed before migration fork_015 count as money moved. To mark one as a return, delete it and add it again with the mark.
- An asset that gained value and received a deposit in between needs two values on two dates, one of them marked.
- Holdings a connection syncs and assets with a growth rule keep their own rules.

## Enforced by

`backend/tests/test_manual_value_returns.py`.
