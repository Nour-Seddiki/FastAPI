"""create name column to reviews

Revision ID: c0f58116d499
Revises: abf1a11fb7bf
Create Date: 2025-09-30 17:53:11.940749

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c0f58116d499'
down_revision: Union[str, Sequence[str], None] = 'abf1a11fb7bf'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("reviews",sa.Column("product_name" , sa.String(),nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("reviews" , "product_name")
