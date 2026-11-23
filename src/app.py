import os

from pathlib import Path

from dotenv import load_dotenv
from flask import Flask
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from src.api.auth import auth_bp

from src.api.models import db
from src.api.routes import api_bp

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")

db.init_app(app)

migrate = Migrate(app, db)


jwt = JWTManager(app)

app.register_blueprint(auth_bp)
app.register_blueprint(api_bp)

@app.route("/")
def home():
    return {"message": "Marketplace API running"}