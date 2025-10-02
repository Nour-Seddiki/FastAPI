"""create product_name column to payments

Revision ID: abf1a11fb7bf
Revises: 74d14453eece
Create Date: 2025-09-30 15:56:29.161219

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'abf1a11fb7bf'
down_revision: Union[str, Sequence[str], None] = '74d14453eece'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('payments',sa.Column('product_name',sa.String() , nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('payments','product_name')
