from database.db import db


class Listing(db.Model):
    __tablename__ = "listings"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(300), nullable=False)

    purchase_price = db.Column(db.Float, default=0)
    repair_cost = db.Column(db.Float, default=0)
    shipping_cost = db.Column(db.Float, default=0)
    ebay_fees = db.Column(db.Float, default=0)
    expected_sale = db.Column(db.Float, default=0)

    status = db.Column(
        db.String(30),
        default="Found"
    )

    notes = db.Column(
        db.Text,
        default=""
    )

    image_url = db.Column(
        db.String(500),
        default=""
    )

    listing_url = db.Column(
        db.String(500),
        default=""
    )

    created = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    @property
    def profit(self):
        return round(
            self.expected_sale
            - self.purchase_price
            - self.repair_cost
            - self.shipping_cost
            - self.ebay_fees,
            2,
        )