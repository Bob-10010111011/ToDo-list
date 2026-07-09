from flask import Flask, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    from .routes.todo import todo_bp # отут буде підсвічуватись, бо тільки за такого запису при виклику функції у файлі run.py виконується код цієї функції
    app.register_blueprint(todo_bp)

    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blueprints.db'

    app.secret_key = 'Super secret key'

    db.init_app(app)

    from app.routes.auth import auth
    app.register_blueprint(auth)

    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"


    from app.models.user import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(user_id)

    @login_manager.unauthorized_handler
    def unauthorized_callback():
        return redirect(url_for('auth.login'))


    from app.routes.profile import profile_bp
    app.register_blueprint(profile_bp)


    from app.models import task

    migrate = Migrate(app, db)

    return app