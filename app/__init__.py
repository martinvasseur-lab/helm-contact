from flask import Flask
from flask_sqlalchemy import SQLAlchemy
# from flask_login import LoginManager
import os

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)


    # @login_manager.user_loader
    # def load_user(user_id):
    #     return User.query.get(int(user_id))

    # Register blueprints
    from .routes.contact import contact as contact_blueprint
    @app.route('/')
    def home():
        return "Hello, Flask!"

    app.register_blueprint(contact_blueprint)

    return app