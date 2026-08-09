#Assigned Treks,Update Slots,Participant List
from flask import Blueprint,jsonify,request,session
from models import User,Trek,Booking
from extensions import db, redis_client
from werkzeug.security import check_password_hash,generate_password_hash
staff_bp = Blueprint("staff", __name__)

@staff_bp.route("/api/staff/treks", methods=["GET"])
def view_assigned_treks():
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"message": "Please login"}),401
    
    user = User.query.get(user_id)

    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}),404
    
    if user.role != "staff":
        return jsonify({"message": "Access denied"}),403


    treks = Trek.query.filter_by(assigned_staff_id=user_id).all()

    results = []

    for trek in treks:
        results.append({
            "id":trek.id,
            "name":trek.name,
            "location":trek.location,
            "difficulty":trek.difficulty,
            "available_slots": trek.available_slots,
            "status": trek.status,
            "start_date": str(trek.start_date),
            "end_date": str(trek.end_date),
        })

    return jsonify(results),200




@staff_bp.route("/api/staff/treks/<int:trek_id>", methods=["GET"]) 
def view_participants(trek_id):

    user_id = session.get("user_id")
    
    if user_id is None:
        return jsonify({"message": "Please login"}),401
        
    user = User.query.get(user_id)
    
    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}),404
        
    if user.role != "staff":
        return jsonify({"message": "Access denied"}),403

    
    trek = Trek.query.get(trek_id)

    if trek is None:
        return jsonify({"message": "Trek not found"}),404
    if trek.assigned_staff_id != user_id:
        return jsonify({"message": "Access denied"}), 403
    
    bookings = Booking.query.filter_by(trek_id=trek_id).all()

    results=[]

    for books in bookings:
        results.append({
            "booking_id": books.id,
            "trekker_name":books.user.name ,
            "email": books.user.email,
            "booking_date": str(books.booking_date),
            "status":books.status ,
            "payment_status":books.payment_status

        })
    return jsonify(results),200



@staff_bp.route("/api/staff/treks/<int:trek_id>", methods=["PUT"]) 
def update_treks(trek_id):

    user_id = session.get("user_id")
    
    if user_id is None:
        return jsonify({"message": "Please login"}),401
        
    user = User.query.get(user_id)
    
    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}),404
        
    if user.role != "staff":
        return jsonify({"message": "Access denied"}),403

    
    trek = Trek.query.get(trek_id)

    if trek is None:
        return jsonify({"message": "Trek not found"}),404
    if trek.assigned_staff_id != user_id:
        return jsonify({"message": "Access denied"}), 403

    data = request.get_json() or {}

    available_slots = data.get("available_slots",trek.available_slots)
    status = data.get("status",trek.status)

    if available_slots < 0 or available_slots > trek.total_slots:
        return jsonify({"message": "Invalid available slots"}), 400
    trek.available_slots = available_slots
    trek.status = status

    db.session.commit()
    redis_client.delete("available_treks")

    return jsonify({"message": "Trek updated successfully","trek_id": trek.id}),200



