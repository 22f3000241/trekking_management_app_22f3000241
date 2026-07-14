from extensions import db

class Trek(db.Model):
    __tablename__ = "treks"

    id = db.Column(db.Integer,primary_key=True,autoincrement=True)
    name = db.Column(db.String(100),nullable=False)
    location=db.Column(db.String(100),nullable=False)
    difficulty=db.Column(db.String(30),nullable=False)
    duration_days=db.Column(db.Integer,nullable=False)
    total_slots  = db.Column(db.Integer,nullable=False)
    available_slots=db.Column(db.Integer,nullable=False)
    status=db.Column(db.String(20),nullable=False)
    start_date = db.Column(db.Date,nullable=False)
    end_date = db.Column(db.Date,nullable=False)
    assigned_staff_id = db.Column(db.Integer,db.ForeignKey("users.id"),nullable=True)
    staff=db.relationship("User",back_populates="managed_treks")
    bookings = db.relationship("Booking",back_populates="trek",lazy=True)




