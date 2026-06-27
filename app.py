from flask import Flask
import os

from config import Config
from database.db import db
from routes import register_routes

app = Flask(__name__)

# Database path
db_path = os.path.abspath(Config.DATABASE)
os.makedirs(os.path.dirname(db_path), exist_ok=True)

app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    from models.listing import Listing
    db.create_all()

register_routes(app)

if __name__ == "__main__":
    app.run(
        host=Config.HOST,
        port=Config.PORT
    )