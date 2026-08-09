#Available Treks,Book Trek,Booking History,Profile

from flask import Blueprint,jsonify,request,session, send_from_directory
from models import User,Trek,Booking
from datetime import datetime
from extensions import db,redis_client
from werkzeug.security import check_password_hash,generate_password_hash
import json
from celery.result import AsyncResult
from celery_app import celery
import os
user_bp = Blueprint("user",__name__)

@user_bp.route("/api/treks",methods=["GET"])
def view_available_treks():

    treks=Trek.query.filter_by(status="OPEN").all()

    results=[]

    for trek in treks:
        results.append({"id": trek.id,"name": trek.name, "location": trek.location,"difficulty": trek.difficulty,"duration_days": trek.duration_days,"available_slots": trek.available_slots, "start_date": str(trek.start_date),"end_date": str(trek.end_date)})
    redis_client.set("available_treks",json.dumps(results),ex=300)
    return jsonify(results),200


@user_bp.route("/api/bookings", methods=["POST"])
def create_booking():
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"message": "Please login"}),401
    
    user = User.query.get(user_id)

    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}),404
    
    if user.role != "trekker":
        return jsonify({"message": "Access denied"}),403

    data = request.get_json() or {}

    trek_id = data.get("trek_id")


    if not trek_id:
        return jsonify({"message": "trek_id is required"}),400
    
    trek_id = data.get("trek_id") 

    

    trek = Trek.query.get(trek_id)

    if trek is None:
        return jsonify({"message": "Trek not found"}),404
    
    existing = Booking.query.filter_by(user_id=user_id,trek_id=trek_id).first()

    if trek.status != "OPEN":
        return jsonify({"message": "Trek is not available"}), 400

    if trek.available_slots<=0:
        return jsonify({"message":"No slots available"}),400

    if existing:
        return jsonify({"message": "You have already booked this trek"}), 400

    book = Booking(user_id=user_id,trek_id=trek.id)

    try:

        db.session.add(book)
        trek.available_slots-=1
        db.session.commit()
        redis_client.delete("available_treks")
        return jsonify({"message": "Booking created successfully","booking_id": book.id}), 201

    except Exception:
        db.session.rollback()
        return jsonify({"message": "Booking Failed"}),500


    
        
@user_bp.route("/api/bookings", methods=["GET"])
def view_bookings():

    user_id = session.get("user_id")
    
    if user_id is None:
        return jsonify({"message": "Please login"}),401
        
    user = User.query.get(user_id)
    
    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}),404
        
    if user.role != "trekker":
        return jsonify({"message": "Access denied"}),403
    

    booked = Booking.query.filter_by(user_id=user_id).all()

    result=[]

    for booking in booked:
        result.append({"booking_id":booking.id,"trek_name":booking.trek.name, "location": booking.trek.location,"booking_date": booking.booking_date.strftime("%d %b %Y, %I:%M %p"), "status":booking.status})

    return jsonify(result),200




@user_bp.route("/api/bookings/<int:booking_id>", methods=["DELETE"])
def cancel_booking(booking_id):
    user_id = session.get("user_id")
        
    if user_id is None:
        return jsonify({"message": "Please login"}),401
            
    user = User.query.get(user_id)
        
    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}),404
            
    if user.role != "trekker":
        return jsonify({"message": "Access denied"}),403

    
    booking = Booking.query.get(booking_id)

    if booking is None:
        return jsonify({"message": "Booking not found"}),404

    if booking.user_id != user_id:
        return jsonify({"message": "Access denied"}), 403

    booking.trek.available_slots +=1
    db.session.delete(booking)
    db.session.commit()
    redis_client.delete("available_treks")

    return jsonify({"message": "Booking cancelled successfully"}), 200
  

@user_bp.route("/api/bookings/export", methods=["POST"])
def export_bookings():
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"message": "Please login"}), 401

    user = User.query.get(user_id)

    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}), 404

    if user.role != "trekker":
        return jsonify({"message": "Access denied"}), 403

    task = celery.send_task("tasks.export_booking_history", args=[user_id])

    return jsonify({"message": "Export started", "task_id": task.id}), 202


@user_bp.route("/api/bookings/export/<task_id>", methods=["GET"])
def export_status(task_id):
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"message": "Please login"}), 401
    result = AsyncResult(task_id, app=celery)
    if not result.ready():
        return jsonify({"status": "processing"}), 200

    if result.failed():
        return jsonify({"status": "failed"}), 500
    return jsonify({"status": "completed", "filename": result.get()}), 200


@user_bp.route("/api/profile", methods=["GET"])
def view_profile():
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"message": "Please login"}), 401
    user = User.query.get(user_id)

    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}), 404

    if user.role != "trekker":
        return jsonify({"message": "Access denied"}), 403

    return jsonify({"id": user.id, "name": user.name, "email": user.email, "contact_number": user.contact_number}), 200



@user_bp.route("/exports/<filename>", methods=["GET"])
def download_export(filename):

    export_folder = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "exports")
    return send_from_directory(export_folder, filename, as_attachment=True)