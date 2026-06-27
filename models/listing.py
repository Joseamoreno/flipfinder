from database.db import db


class Listing(db.Model):
    __tablename__ = "listings"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(300), nullable=False)
    price = db.Column(db.Float)
    shipping = db.Column(db.Float)
    total_cost = db.Column(db.Float)
    estimated_sale = db.Column(db.Float)
    estimated_profit = db.Column(db.Float)

    url = db.Column(db.String(600))
    image = db.Column(db.String(600))

    status = db.Column(db.String(50), default="Found")

    created = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    def __repr__(self):
        return f"<Listing {self.title}>"
