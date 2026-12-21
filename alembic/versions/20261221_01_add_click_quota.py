"""add click quota

Revision ID: 20261221_01
Revises: 20260612_01
"""

from alembic import op
import sqlalchemy as sa


revision = "20261221_01"
down_revision = "20260612_01"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("urls", sa.Column("max_clicks", sa.Integer(), nullable=True))
    op.add_column(
        "urls",
        sa.Column("click_count", sa.Integer(), nullable=False, server_default="0"),
    )
    # Count the clicks that existing links already have
    op.execute(
        "UPDATE urls SET click_count = "
        "(SELECT COUNT(*) FROM clicks WHERE clicks.url_id = urls.id)"
    )


def downgrade() -> None:
    op.drop_column("urls", "click_count")
    op.drop_column("urls", "max_clicks")
