from datetime import datetime

from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

from app import db




class User(db.Model, UserMixin):
    __tablename__ = 'users'

    user_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String, unique=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String, nullable=False)
    tasks = db.relationship("Task", backref="user", lazy=True)


    first_name = db.Column(db.String(50))
    last_name = db.Column(db.String(50))
    avatar_path = db.Column(db.String(255))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)


    def set_password(self, password):
        self.password_hash = generate_password_hash(password)


    def check_password(self, password):
       return check_password_hash(self.password_hash, password)


    def __repr__(self):
        return f'<User: {self.username}>'


    def get_id(self):
        return str(self.user_id)

    @property
    def id(self):
        return self.user_id
