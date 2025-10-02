"""create order_id column to payments

Revision ID: 74d14453eece
Revises: 0f7f00324024
Create Date: 2025-09-30 15:48:29.853926

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '74d14453eece'
down_revision: Union[str, Sequence[str], None] = '0f7f00324024'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("payments",sa.Column("order_id" , sa.String(),nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("payments" , "order_id")
