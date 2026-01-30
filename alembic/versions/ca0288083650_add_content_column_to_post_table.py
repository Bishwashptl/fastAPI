"""add content column to post table

Revision ID: ca0288083650
Revises: 6bac1ed39eb7
Create Date: 2026-01-29 23:02:56.821136

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ca0288083650'
down_revision: Union[str, Sequence[str], None] = '6bac1ed39eb7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts",sa.Column('content',sa.String(),nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts","content")
    pass
