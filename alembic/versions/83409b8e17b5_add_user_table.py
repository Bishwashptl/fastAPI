"""add user table

Revision ID: 83409b8e17b5
Revises: ca0288083650
Create Date: 2026-01-29 23:11:39.330632

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '83409b8e17b5'
down_revision: Union[str, Sequence[str], None] = 'ca0288083650'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('users',
                    sa.Column('id',sa.Integer(),nullable=False,primary_key = True),
                    sa.Column('email',sa.String(),nullable=False),
                    sa.Column('password',sa.String(),nullable=False),
                    sa.Column('created_at',sa.TIMESTAMP(timezone=True),server_default=sa.text("now()"),nullable=False),
                    sa.UniqueConstraint("email"))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('users')
    pass
