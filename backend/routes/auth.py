from flask import Blueprint,jsonify,request,session
from models import User
from werkzeug.security import check_password_hash,generate_password_hash
from extensions import db

auth_bp = Blueprint("auth",__name__)

@auth_bp.route("/api/login",methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    
    if not email or not password:
        return jsonify({"message": "Email and password are required"}), 400
    user = User.query.filter_by(email=email).first()

    if user is None:
        return jsonify({"message": "User not found"}),404
    
    if not check_password_hash(user.password, password):
            return jsonify({"message":"Invalid password"}),401
    session.clear()
    session["user_id"] = user.id

    return jsonify({"message":"Login Successful","name":user.name,"role":user.role}),200

    
@auth_bp.route("/api/profile", methods=["GET"])

def profile():
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"message": "Please Login"}),404
    #user = User.query.filter_by(id=user_id).first()

    user = User.query.get(user_id)

    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}),404

    return jsonify({"name":user.name,"email": user.email,"role":user.role}),200



@auth_bp.route("/api/logout", methods=["POST"])
def logout():
    session.clear()
    
    return jsonify({ "message": "Logout Successful"}),200

@auth_bp.route("/api/profile", methods=["PUT"])
def update_profile():
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"message": "Please Login"}), 401

    user = User.query.get(user_id)

    if user is None:
        session.clear()
        return jsonify({"message": "User not found"}), 404

    data = request.get_json() or {}

    user.name = data.get("name", user.name)
    user.email = data.get("email", user.email)

    db.session.commit()

    return jsonify({"message": "Profile updated successfully"}), 200



@auth_bp.route("/api/register", methods=["POST"])
def register():
    data = request.get_json() or {}

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    if not name or not email or not password:
        return jsonify({"message": "Name, email and password are required"}), 400

    existing_user = User.query.filter_by(email=email).first()

    if existing_user:
        return jsonify({"message": "Email already registered"}), 400

    user = User(
        name=name,
        email=email,
        password=generate_password_hash(password),
        role="trekker"
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "Registration successful"}), 201