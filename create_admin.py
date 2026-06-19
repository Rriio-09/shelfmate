"""
Script to create the first admin user
"""
import os
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash
from app import create_app
from app.extensions import db
from app.models import Student

load_dotenv()

app = create_app()

with app.app_context():
    # Check if admin already exists
    admin = Student.query.filter_by(email="mohsinabanu1010@gmail.com").first()
    
    if admin:
        print(f"Admin user already exists: {admin.email}")
        print(f"Is Admin: {admin.is_admin}")
        print(f"Approved: {admin.approved}")
    else:
        # Create new admin user
        new_admin = Student(
            name="Admin",
            usn="ADMIN001",
            department="Admin",
            section="A",
            semester="1",
            academic_status="active",
            contact="9876543210",
            email="mohsinabanu1010@gmail.com",
            password=generate_password_hash("root@123"),  # Your password here
            approved=True,
            is_admin=True,
        )
        db.session.add(new_admin)
        db.session.commit()
        print("✓ Admin user created successfully!")
        print(f"Email: {new_admin.email}")
        print(f"Password: root@123")
        print(f"Login at: /admin_login")
