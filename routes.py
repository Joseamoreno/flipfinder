from flask import render_template, request, redirect

from database.db import db
from models.listing import Listing


def register_routes(app):

    @app.route("/")
    def home():

        listings = Listing.query.all()

        return render_template(
            "index.html",
            listings=listings
        )


    @app.route("/add", methods=["POST"])
    def add_listing():

        listing = Listing(

            title=request.form["title"],

            purchase_price=float(
                request.form.get("purchase_price") or 0
            ),

            repair_cost=float(
                request.form.get("repair_cost") or 0
            ),

            shipping_cost=float(
                request.form.get("shipping_cost") or 0
            ),

            ebay_fees=float(
                request.form.get("ebay_fees") or 0
            ),

            expected_sale=float(
                request.form.get("expected_sale") or 0
            ),

            status=request.form.get(
                "status",
                "Found"
            ),

            notes=request.form.get(
                "notes",
                ""
            )

        )

        db.session.add(listing)

        db.session.commit()

        return redirect("/")


    @app.route("/delete/<int:id>")
    def delete_listing(id):

        listing = Listing.query.get_or_404(id)

        db.session.delete(listing)

        db.session.commit()

        return redirect("/")


    @app.route("/edit/<int:id>", methods=["GET", "POST"])
    def edit_listing(id):

        listing = Listing.query.get_or_404(id)

        if request.method == "POST":

            listing.title = request.form["title"]

            listing.purchase_price = float(
                request.form.get("purchase_price") or 0
            )

            listing.repair_cost = float(
                request.form.get("repair_cost") or 0
            )

            listing.shipping_cost = float(
                request.form.get("shipping_cost") or 0
            )

            listing.ebay_fees = float(
                request.form.get("ebay_fees") or 0
            )

            listing.expected_sale = float(
                request.form.get("expected_sale") or 0
            )

            listing.status = request.form.get("status")

            listing.notes = request.form.get("notes")

            db.session.commit()

            return redirect("/")

        return render_template(
            "edit.html",
            listing=listing
        )