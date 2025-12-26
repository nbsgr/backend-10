from repository import validate_email, validate_credentials
from models import db, User
from email_manager import send_email
from jwt_manager import generate_token, validate_token

class UserManager:
    def add_user(self, data):
        if validate_email(data['email']) > 0:
            return "401::Email Id already existed"
        user = User(email=data['email'], fullname=data['fullname'], role=data['role'], password=data['password'])
        db.session.add(user)
        db.session.commit()
        return "200::User Registered Successfully"

    def recover_password(self, email):
        user = User.query.filter_by(email=email).first()
        if not user:
            return "401::Email Id not found"
        message = f"Dear {user.fullname}\n\nYour Password is:{user.password}"
        return send_email(user.email, "Job-portal Recovered Password", message)

    def validate_credentials(self, email, password):
        if validate_credentials(email, password) > 0:
            token = generate_token(email)
            return "200::" + token
        else:
            return "401:: Invalid Credentials"

    def get_fullname(self, token):
        email = validate_token(token)
        if email == "401":
            return "401::Token Expired"
        user = User.query.filter_by(email=email).first()
        return user.fullname if user else "401::Email not found"
