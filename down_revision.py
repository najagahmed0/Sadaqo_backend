from alembic import op
import sqlalchemy as sa

revision = "7e9e418e4a5c"
down_revision = "d3c1896286d8"
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.add_column("campaigns", sa.Column("updated_at", sa.DateTime(), nullable=True))

def downgrade() -> None:
    op.drop_column("campaigns", "updated_at")
