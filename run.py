from app import create_app
from app.extensions import db

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Ensure we have an admin user for initial testing
        from app.models import User, Profile
        from werkzeug.security import generate_password_hash
        admin = User.query.filter_by(email="admin@school.com").first()
        if not admin:
            admin = User(username="admin", email="admin@school.com", role="ADMIN")
            admin.password_hash = generate_password_hash("password")
            db.session.add(admin)
            db.session.commit()
            profile = Profile(user_id=admin.id)
            db.session.add(profile)
            db.session.commit()
            print("Created default admin user (email: admin@school.com, password: password)")
            
    app.run(debug=True)
