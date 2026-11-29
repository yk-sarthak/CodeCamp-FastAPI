"""add users table

Revision ID: 8280a40bb660
Revises: 7f9b074b36ed
Create Date: 2026-11-27 15:05:59.892893

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8280a40bb660'
down_revision: Union[str, Sequence[str], None] = '7f9b074b36ed'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('users',
                    sa.Column('id', sa.Integer(), primary_key=True,nullable=False),
                    sa.Column('email', sa.String(), nullable=False, unique=True),
                    sa.Column('password', sa.String(), nullable=False),
                    sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False))  
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('users')
    pass
