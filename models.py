from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    email = db.Column(db.String(120), primary_key=True)
    fullname = db.Column(db.String(120), nullable=False)
    role = db.Column(db.Integer, nullable=False)
    password = db.Column(db.String(128), nullable=False)

    def __repr__(self):
        return f'<User(fullname={self.fullname}, email={self.email}, role={self.role})>'
