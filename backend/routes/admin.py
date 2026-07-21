#Create Trek,Delete Trek,Create Staff,Dashboard

from flask import Blueprint,jsonify,request,session
from models import User,Trek
from datetime import datetime
from extensions import db

admin_bp = Blueprint("admin",__name__)


@admin_bp.route("/api/admin/create-trek",methods=["POST"])

def create_trek():
    #Authentication...
    user_id = session.get("user_id")

    if user_id is None:
        session.clear()
        return jsonify({"message": "Please login"}),401
    #Getting the user...
    user = User.query.get(user_id)
    if user is None:
        return jsonify({"message": "User not found"}),404
    #Authorization..
    if user.role != "admin":
        return jsonify({"message": "Access denied"}),403  #Logged in but not allowed


    data = request.get_json()
    name = data.get("name")
    location = data.get("location")
    difficulty = data.get("difficulty")
    duration_days =data.get("duration_days")
    total_slots = data.get("total_slots")
    start_date = data.get("start_date")
    end_date = data.get("end_date")
    assigned_staff_id = data.get("assigned_staff_id")

    if not all([name,location,difficulty,duration_days,total_slots,start_date,end_date]):
        return jsonify({"message": "All required fields must be provided."}),400
    
    try:
        start_date = datetime.strptime(start_date, "%Y-%m-%d").date()
        end_date = datetime.strptime(end_date, "%Y-%m-%d").date()
    except ValueError:
        return jsonify({"message": "Dates must be in YYYY-MM-DD format"}),400
    

    new_trek = Trek(
        name=name,
        location=location,
        difficulty=difficulty,
        duration_days=duration_days,
        total_slots=total_slots,
        available_slots=total_slots,
        start_date=start_date,
        end_date=end_date,
        assigned_staff_id=assigned_staff_id,
        status="AVAILABLE"

    )
    db.session.add(new_trek)
    db.session.commit()


    return jsonify({"message": "Trek created sucessfully","trek_id": new_trek.id}),201




@admin_bp.route("/api/admin/treks", methods=["GET"])

def read_trek():
    user_id = session.get("user_id")
    

    if user_id is None:
        return jsonify({"message": "Please login"}),401
    #Getting the user...
    user = User.query.get(user_id)
    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}),404
    #Authorization..
    if user.role != "admin":
        return jsonify({"message": "Access denied"}),403  #Logged in but not allowed
    
    
    treks = Trek.query.all()

    trek_list=[]

    for trek in treks:
        trek_list.append({
            "id":trek.id,
            "name":trek.name,
            "location":trek.location,
            "difficulty":trek.difficulty,
            "duration_days":trek.duration_days,
            "total_slots": trek.total_slots,
            "available_slots": trek.available_slots,
            "status": trek.status,
            "start_date": str(trek.start_date),
            "end_date": str(trek.end_date),
            "assigned_staff_id": trek.assigned_staff_id
        })

    return jsonify(trek_list),200



@admin_bp.route("/api/admin/update-trek/<int:trek_id>", methods=["PUT"])
def update_trek(trek_id):
    #Auth
    user_id = session.get("user_id")
    
    if user_id is None:
        return jsonify({"message": "Please login"}),401
    
    # user
    user = User.query.get(user_id)
    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}),404
    
    #authori
    if user.role != "admin":
        return jsonify({"message": "Access denied"}),403
    
    # finding trek
    trek = Trek.query.get(trek_id)
    if trek is None:
        return jsonify({"message": "Trek not found"}),404
    # request data
    data = request.get_json() or {}
    #if name is provided update it . otherwise keep the existing value
    trek.name = data.get("name",trek.name)
    trek.location = data.get("location",trek.location)
    trek.difficulty = data.get("difficulty",trek.difficulty)
    trek.duration_days =data.get("duration_days",trek.duration_days)
    trek.total_slots = data.get("total_slots",trek.total_slots)
    trek.available_slots = data.get("available_slots", trek.available_slots)
    trek.assigned_staff_id = data.get("assigned_staff_id", trek.assigned_staff_id)
    trek.status = data.get("status", trek.status)
    start_date = data.get("start_date")
    end_date = data.get("end_date")

    if start_date:
        try:
            trek.start_date = datetime.strptime(start_date, "%Y-%m-%d").date()
        except ValueError:
            return jsonify({"message": "start_date must be in YYYY-MM-DD format"}),400
    if end_date:
        try:
            trek.end_date = datetime.strptime(end_date, "%Y-%m-%d").date()
        except ValueError:
            return jsonify({"message": "end_date must be in YYYY-MM-DD format"}),400
        
    #validate date..
    if trek.end_date < trek.start_date:
        return jsonify({"message": "End date cannot be before start date"}),400

    db.session.commit()

    return jsonify({"message": "Trek updated successfully","trek_id": trek.id}),200





@admin_bp.route("/api/admin/delete-trek/<int:trek_id>", methods=["DELETE"])
def delete_trek(trek_id):
    #Auth
    user_id = session.get("user_id")
    
    if user_id is None:
        return jsonify({"message": "Please login"}),401
    
    # user
    user = User.query.get(user_id)
    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}),404
    
    #authori
    if user.role != "admin":
        return jsonify({"message": "Access denied"}),403
    
    # finding trek
    trek = Trek.query.get(trek_id)
    if trek is None:
        return jsonify({"message": "Trek not found"}),404
    
    db.session.delete(trek)
    db.session.commit()

    return jsonify({"message":"Trek deleted successfully"}),200
