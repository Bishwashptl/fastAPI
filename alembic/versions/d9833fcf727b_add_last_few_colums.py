"""add last few colums

Revision ID: d9833fcf727b
Revises: b62b3ff744b1
Create Date: 2026-01-29 23:42:03.510208

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd9833fcf727b'
down_revision: Union[str, Sequence[str], None] = 'b62b3ff744b1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts",sa.Column('published',sa.Boolean(),nullable=False,server_default='True'))
    op.add_column("posts",sa.Column('created_at',sa.TIMESTAMP(timezone=True),nullable=False,server_default=sa.text('NOW()')))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts',"published")
    op.drop_column('posts','created_at')
    pass
