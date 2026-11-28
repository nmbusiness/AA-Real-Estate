
import os

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from dotenv import load_dotenv


# ==================================
# INITIALIZE EXTENSIONS
# ==================================

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()


# ==================================
# APPLICATION FACTORY
# ==================================

def create_app():

    # Load environment variables
    load_dotenv()

    app = Flask(__name__)

    # Application configuration
    app.config["SECRET_KEY"] = os.getenv(
        "SECRET_KEY",
        "development-secret-key"
    )

    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL",
        "sqlite:///aa_real_estate.db"
    )

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    # Flask-Login configuration
    login_manager.login_view = "main.home"

    # ==================================
    # IMPORT MODELS
    # ==================================

    from app.models import User

    # ==================================
    # FLASK-LOGIN USER LOADER
    # ==================================

    @login_manager.user_loader
    def load_user(user_id):

        return db.session.get(User, int(user_id))

    # ==================================
    # REGISTER BLUEPRINTS
    # ==================================

    from app.routes import main

    app.register_blueprint(main)

    return app
