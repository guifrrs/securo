"""asset_values: mark a manual value whose change is a return

Revision ID: fork_015
Revises: fork_014
Create Date: 2026-12-24

Existing values keep the default: their change counts as money moved in or out.
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision = "fork_015"
down_revision = "fork_014"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "asset_values",
        sa.Column("is_return", sa.Boolean(), server_default=sa.false(), nullable=False),
    )


def downgrade() -> None:
    op.drop_column("asset_values", "is_return")
