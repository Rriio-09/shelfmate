"""baseline schema

Revision ID: 7093265a8bc8
Revises: 
Create Date: 2026-03-19 07:09:59.252261

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '7093265a8bc8'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'books',
        sa.Column('book_id', sa.Integer(), nullable=False),
        sa.Column('title', sa.String(length=100), nullable=True),
        sa.Column('author', sa.String(length=100), nullable=True),
        sa.Column('department', sa.String(length=50), nullable=True),
        sa.Column('subject', sa.String(length=50), nullable=True),
        sa.Column('cover_image', sa.String(length=255), nullable=True),
        sa.Column('total_copies', sa.Integer(), nullable=True),
        sa.Column('issued_copies', sa.Integer(), nullable=True),
        sa.PrimaryKeyConstraint('book_id'),
    )
    op.create_table(
        'students',
        sa.Column('student_id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=100), nullable=True),
        sa.Column('usn', sa.String(length=50), nullable=True),
        sa.Column('department', sa.String(length=50), nullable=True),
        sa.Column('section', sa.String(length=10), nullable=True),
        sa.Column('semester', sa.String(length=20), nullable=True),
        sa.Column('academic_status', sa.String(length=20), nullable=True),
        sa.Column('completion_year', sa.Integer(), nullable=True),
        sa.Column('profile_image', sa.String(length=255), nullable=True),
        sa.Column('contact', sa.String(length=20), nullable=True),
        sa.Column('email', sa.String(length=100), nullable=True),
        sa.Column('password', sa.String(length=200), nullable=True),
        sa.Column('approved', sa.Boolean(), nullable=True),
        sa.Column('is_admin', sa.Boolean(), nullable=True),
        sa.PrimaryKeyConstraint('student_id'),
        sa.UniqueConstraint('email'),
    )
    op.create_table(
        'student_update_requests',
        sa.Column('request_id', sa.Integer(), nullable=False),
        sa.Column('student_id', sa.Integer(), nullable=False),
        sa.Column('requested_contact', sa.String(length=20), nullable=True),
        sa.Column('requested_section', sa.String(length=10), nullable=True),
        sa.Column('requested_profile_image', sa.String(length=255), nullable=True),
        sa.Column('status', sa.String(length=20), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('reviewed_at', sa.DateTime(), nullable=True),
        sa.Column('admin_note', sa.String(length=255), nullable=True),
        sa.ForeignKeyConstraint(['student_id'], ['students.student_id']),
        sa.PrimaryKeyConstraint('request_id'),
    )
    op.create_table(
        'transactions',
        sa.Column('txn_id', sa.Integer(), nullable=False),
        sa.Column('student_id', sa.Integer(), nullable=False),
        sa.Column('book_id', sa.Integer(), nullable=False),
        sa.Column('status', sa.String(length=50), nullable=False),
        sa.Column('issue_date', sa.Date(), nullable=True),
        sa.Column('due_date', sa.Date(), nullable=True),
        sa.Column('return_date', sa.Date(), nullable=True),
        sa.Column('barcode', sa.String(length=100), nullable=True),
        sa.Column('admin_note', sa.String(length=255), nullable=True),
        sa.Column('reminder_sent_at', sa.Date(), nullable=True),
        sa.ForeignKeyConstraint(['book_id'], ['books.book_id']),
        sa.ForeignKeyConstraint(['student_id'], ['students.student_id']),
        sa.PrimaryKeyConstraint('txn_id'),
        sa.UniqueConstraint('barcode'),
    )


def downgrade():
    op.drop_table('transactions')
    op.drop_table('student_update_requests')
    op.drop_table('students')
    op.drop_table('books')
