"""add remaining columns to posts table

Revision ID: cf5102589437
Revises: 306ecdf4d7b1
Create Date: 2026-11-29 12:21:41.361666

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from websockets import serve


# revision identifiers, used by Alembic.
revision: str = 'cf5102589437'
down_revision: Union[str, Sequence[str], None] = '306ecdf4d7b1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    op.add_column('posts', sa.Column('published', sa.Boolean(), nullable=False, server_default=sa.text('TRUE')))
    op.add_column('posts', sa.Column('created_at', sa.TIMESTAMP(timezone=True), nullable=False, server_default=sa.text('now()')))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'content')
    op.drop_column('posts', 'created_at')
    op.drop_column('posts', 'published')
