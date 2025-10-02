"""create product_name column to wishlists

Revision ID: 79de2af57e93
Revises: c0f58116d499
Create Date: 2025-10-01 18:24:51.259972

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '79de2af57e93'
down_revision: Union[str, Sequence[str], None] = 'c0f58116d499'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("wishlists",sa.Column("product_name" , sa.String(),nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("wishlists" , "product_name")
