from models import User

def validate_email(email):
    return User.query.filter_by(email=email).count()

def validate_credentials(email, password):
    return User.query.filter_by(email=email, password=password).count()
