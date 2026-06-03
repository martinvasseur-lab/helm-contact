from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import os
from flask_cors import CORS

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)



    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv("DATABASE_URL_CONTACT")
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    frozentend_url=os.getenv('FRONTEND_URL')
    CORS(app, origins=[os.getenv(frozentend_url)])

    # Initialize extensions with app
    db.init_app(app)
    migrate.init_app(app, db)

    from .models.contact import Contact

    with app.app_context():
        db.create_all()

    # Register blueprints
    from .routes.contact import contact as contact_blueprint

    app.register_blueprint(contact_blueprint)

    return app