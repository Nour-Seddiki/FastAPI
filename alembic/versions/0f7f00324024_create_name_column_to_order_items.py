"""create name column to order_items

Revision ID: 0f7f00324024
Revises: e91940819e7a
Create Date: 2025-09-30 11:03:08.978266

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0f7f00324024'
down_revision: Union[str, Sequence[str], None] = 'e91940819e7a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("order_items",sa.Column("name" , sa.String(),nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("order_items" , "name")
