"""Initial migration

Revision ID: f7f0a7cc178e
Revises: edeb878227d7
Create Date: 2025-08-17 14:54:42.914189

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f7f0a7cc178e'
down_revision: Union[str, Sequence[str], None] = 'edeb878227d7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
