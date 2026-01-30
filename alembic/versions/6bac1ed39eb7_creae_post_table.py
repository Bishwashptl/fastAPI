"""creae post table

Revision ID: 6bac1ed39eb7
Revises: ce20e47f7d2c
Create Date: 2026-01-29 22:44:05.105944

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6bac1ed39eb7'
down_revision: Union[str, Sequence[str], None] = 'ce20e47f7d2c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table("posts",sa.Column('id',sa.Integer(),nullable=False,primary_key=True),
                    sa.Column('title',sa.String(),nullable=False))
    
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("posts")
    pass
