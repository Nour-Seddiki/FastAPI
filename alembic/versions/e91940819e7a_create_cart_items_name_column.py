"""create cart_items name column

Revision ID: e91940819e7a
Revises: 
Create Date: 2025-09-28 21:39:05.802774

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e91940819e7a'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("cart_items",sa.Column("name" , sa.String(),nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("cart_items" , "name")
