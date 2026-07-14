from extensions import db

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer,primary_key=True,autoincrement=True)
    name = db.Column(db.String(100),nullable=False)
    email =db.Column(db.String(120),unique=True,nullable=False)
    password = db.Column(db.String(200),nullable=False)
    role = db.Column(db.String(20), nullable=False)
    contact_number = db.Column(db.String(15))
    is_active = db.Column(db.Boolean, default=True)
    is_blacklisted = db.Column(db.Boolean,default=False)
    experience_years=db.Column(db.Integer,nullable=True)
    specialization=db.Column(db.String(100),nullable=True)
    managed_treks=db.relationship("Trek",back_populates="staff",lazy=True)
    bookings = db.relationship("Booking",back_populates="user",lazy=True)


