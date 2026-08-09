#Create Trek,Delete Trek,Create Staff,Dashboard

from flask import Blueprint,jsonify,request,session
from models import User,Trek,Booking
from datetime import datetime
from extensions import db
from werkzeug.security import check_password_hash,generate_password_hash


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
        status="OPEN"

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



@admin_bp.route("/api/admin/create-staff", methods=["POST"])
def create_staff():
    user_id = session.get("user_id")

    if user_id is None:
        
        return jsonify({"message": "Please login"}),401
    
    user = User.query.get(user_id)

    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}),404
    
    if user.role != "admin":
        return jsonify({"message": "Access denied"}),403 
    
    
    data = request.get_json() or {}
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    contact_number = data.get("contact_number")
    #role = data.get("role")

    if not all([name,email,password,contact_number]):
        return jsonify({"message": "All required fields must be provided."}),400

    existing_user = User.query.filter_by(email=email).first()

    if existing_user:
        return jsonify({
            "message": "Email already exits."
        }),409
    
    hashed_password = generate_password_hash(password)

    new_staff = User(name=name,email=email,password=hashed_password,contact_number=contact_number,role="staff")

    db.session.add(new_staff)
    db.session.commit()

    return jsonify({"message": "Staff created successfully","staff_id": new_staff.id}),201
    

@admin_bp.route("/api/admin/staff", methods=["GET"])
def get_staff():
    user_id = session.get("user_id")
    if user_id is None:
        return jsonify({"message": "Please login"}),401
    user = User.query.get(user_id)
    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}),404
    if user.role != "admin":
        return jsonify({"message": "Access denied"}),403  
    
    staffs = User.query.filter_by(role="staff").all()
    
    staff_list=[]

    for staff in staffs:
        staff_list.append({"id": staff.id,"name": staff.name,"email": staff.email,"password": staff.password,"contact_number": staff.contact_number,"experience_years": staff.experience_years,"specialization": staff.specialization,"is_active": staff.is_active,"is_blacklisted": staff.is_blacklisted})
    

    return jsonify(staff_list),200


@admin_bp.route("/api/admin/update-staff/<int:staff_id>", methods=["PUT"])
def update_staff(staff_id):
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"message": "Please login"}),401
    
    user = User.query.get(user_id)
    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}),404
    if user.role != "admin":
        return jsonify({"message": "Access denied"}),403
    
    # staff members
    staff = User.query.filter_by(id=staff_id).first()
    if staff is None:
        return jsonify({"message": "Staff not found"}),404
    
    data = request.get_json() or {}

    new_email = data.get("email",staff.email)
    if new_email!=staff.email:
        existing_user = User.query.filter_by(email=new_email).first()

        if existing_user:
            return jsonify({"message": "Email already exists"}),409
    
    staff.email = new_email
    #other fields
    staff.name = data.get("name",staff.name)
    #staff.password = data.get("password",staff.password)
    staff.contact_number = data.get("contact_number",staff.contact_number)
    staff.is_active=data.get("is_active",staff.is_active)
    staff.is_blacklisted = data.get("is_blacklisted",staff.is_blacklisted)
    staff.experience_years=data.get("experience_years",staff.experience_years)
    staff.specialization = data.get("specialization",staff.specialization)

    db.session.commit()

    return jsonify({"message": "Staff updated successfully","staff_id": staff.id}),200



@admin_bp.route("/api/admin/delete-staff/<int:staff_id>", methods=["DELETE"])
def delete_staff(staff_id):
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"message": "Please login"}),401
    
    user = User.query.get(user_id)

    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}),404
    
    if user.role != "admin":
        return jsonify({"message": "Access denied"}),403
    
    staff = User.query.filter_by(id=staff_id,role="staff").first()
    if staff is None:
        return jsonify({"message": "Staff not found"}),404
    
    db.session.delete(staff)
    db.session.commit()

    return jsonify({"message":" Staff deleted successfully"}),200


@admin_bp.route("/api/admin/treks/<int:trek_id>", methods=["GET"])
def get_trek(trek_id):

    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"message": "Please login"}), 401

    user = User.query.get(user_id)

    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}), 404

    if user.role != "admin":
        return jsonify({"message": "Access denied"}), 403

    trek = Trek.query.get(trek_id)

    if trek is None:
        return jsonify({"message": "Trek not found"}), 404

    return jsonify({
        "id": trek.id,
        "name": trek.name,
        "location": trek.location,
        "difficulty": trek.difficulty,
        "duration_days": trek.duration_days,
        "total_slots": trek.total_slots,
        "available_slots": trek.available_slots,
        "status": trek.status,
        "start_date": str(trek.start_date),
        "end_date": str(trek.end_date),
        "assigned_staff_id": trek.assigned_staff_id
    }), 200



@admin_bp.route("/api/admin/dashboard", methods=["GET"])
def admin_dashboard():
    user_id = session.get("user_id")
    if user_id is None:
        return jsonify({"message":"Please login"}),401

    user = User.query.get(user_id)
    if user is None:
        session.clear()
        return jsonify({"message":"User not found"}),404

    if user.role != "admin":
        return jsonify({"message":"Access denied"}),403

    total_treks = Trek.query.count()
    total_staff = User.query.filter_by(role="staff").count()
    total_users = User.query.filter_by(role="trekker").count()
    total_bookings = Booking.query.count()

    return jsonify({"total_treks": total_treks,"total_staff": total_staff,"total_users":total_users,"total_bookings":total_bookings
    }),200


@admin_bp.route("/api/admin/staff/<int:staff_id>", methods=["GET"])
def get_staff_by_id(staff_id):

    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"message": "Please login"}),401

    user = User.query.get(user_id)

    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}),404

    if user.role != "admin":
        return jsonify({"message": "Access denied"}),403

    staff = User.query.filter_by(id=staff_id, role="staff").first()

    if staff is None:
        return jsonify({"message": "Staff not found"}),404

    return jsonify({
        "id": staff.id,
        "name": staff.name,
        "email": staff.email,
        "contact_number": staff.contact_number,
        "experience_years": staff.experience_years,
        "specialization": staff.specialization,
        "is_active": staff.is_active,
        "is_blacklisted": staff.is_blacklisted
    }),200




@admin_bp.route("/api/admin/users", methods=["GET"])
def get_users():
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"message": "Please login"}), 401

    user = User.query.get(user_id)

    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}), 404

    if user.role != "admin":
        return jsonify({"message": "Access denied"}), 403

    users = User.query.filter_by(role="trekker").all()

    user_list = []

    for user in users:
        user_list.append({"id": user.id, "name": user.name, "email": user.email, "contact_number": user.contact_number, "is_active": user.is_active, "is_blacklisted": user.is_blacklisted})

    return jsonify(user_list), 200



@admin_bp.route("/api/admin/update-user/<int:user_id>", methods=["PUT"])
def update_user(user_id):

    user = User.query.get(user_id)

    if user is None:
        return jsonify({"message": "User not found"}), 404

    data = request.get_json() or {}

    if "name" in data:
        user.name = data["name"]

    if "email" in data:
        user.email = data["email"]

    if "contact_number" in data:
        user.contact_number = data["contact_number"]

    if "role" in data:
        user.role = data["role"]

    if "is_active" in data:
        user.is_active = data["is_active"]

    if "is_blacklisted" in data:
        user.is_blacklisted = data["is_blacklisted"]

    try:
        db.session.commit()

        return jsonify({
            "message": "User updated successfully"
        }), 200

    except Exception as e:
        db.session.rollback()

        return jsonify({
            "message": "Failed to update user"
        }), 500



@admin_bp.route("/api/admin/users/<int:user_id>", methods=["GET"])
def get_user_by_id(user_id):

    admin_id = session.get("user_id")

    if admin_id is None:
        return jsonify({"message": "Please login"}), 401

    admin = User.query.get(admin_id)

    if admin is None:
        session.clear()
        return jsonify({"message": "User not found"}), 404

    if admin.role != "admin":
        return jsonify({"message": "Access denied"}), 403

    user = User.query.filter_by(
        id=user_id,
        role="trekker"
    ).first()

    if user is None:
        return jsonify({"message": "User not found"}), 404

    return jsonify({
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "contact_number": user.contact_number,
        "role": user.role,
        "is_active": user.is_active,
        "is_blacklisted": user.is_blacklisted
    }), 200