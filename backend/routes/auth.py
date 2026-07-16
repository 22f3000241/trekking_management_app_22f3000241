from flask import Blueprint,jsonify,request
from models import User
from werkzeug.security import check_password_hash

auth_bp = Blueprint("auth",__name__)

@auth_bp.route("/api/login",methods=["POST"])
def login():
    data = request.get_json()
    email = data["email"]
    password = data["password"]
    user = User.query.filter_by(email=email).first()

    if user is None:
        return jsonify({"message": "User not found"}),404
    
    if not check_password_hash(user.password, password):
            return jsonify({"message":"Invalid password"}),401
        
    return jsonify({"message":"Login Successful","name":user.name,"role":user.role}),200

    




