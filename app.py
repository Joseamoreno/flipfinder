from flask import Flask, render_template, request, redirect
import os

from config import Config
from database.db import db

app = Flask(__name__)

# Build an absolute path to the SQLite database
db_path = os.path.abspath(Config.DATABASE)

# Ensure the database directory exists
os.makedirs(os.path.dirname(db_path), exist_ok=True)

app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    from models.listing import Listing
    db.create_all()


@app.route("/")
def home():
    from models.listing import Listing

    listings = Listing.query.all()

    return render_template(
        "index.html",
        listings=listings
    )


@app.route("/add", methods=["POST"])
def add_listing():
    from models.listing import Listing

    listing = Listing(
        title=request.form["title"],
        price=float(request.form["price"] or 0)
    )

    db.session.add(listing)
    db.session.commit()

    return redirect("/")

@app.route("/delete/<int:id>")
def delete_listing(id):

    from models.listing import Listing

    listing = Listing.query.get_or_404(id)

    db.session.delete(listing)

    db.session.commit()

    return redirect("/")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_listing(id):

    from models.listing import Listing

    listing = Listing.query.get_or_404(id)

    if request.method == "POST":

        listing.title = request.form["title"]

        listing.price = float(
            request.form["price"] or 0
        )

        db.session.commit()

        return redirect("/")

    return render_template(
        "edit.html",
        listing=listing
    )

if __name__ == "__main__":
    app.run(
        host=Config.HOST,
        port=Config.PORT
    )

