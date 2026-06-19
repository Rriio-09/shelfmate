"""
Script to reset admin password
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
    admin = Student.query.filter_by(email="mohsinabanu1010@gmail.com").first()
    
    if admin:
        admin.password = generate_password_hash("root@123")
        db.session.commit()
        print("✓ Admin password updated successfully!")
        print(f"Email: {admin.email}")
        print(f"New Password: root@123")
        print(f"Login at: /admin_login")
    else:
        print("Admin user not found")
