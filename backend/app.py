from flask import Flask
from flask_cors import CORS

from extensions import db

from models import *

from seed import seed_database

from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.user import user_bp
from routes.staff import staff_bp



app=None

def create_app():
    app=Flask(__name__)
    CORS(
    app,origins=["http://localhost:5173"],supports_credentials=True)
    app.secret_key="your_secret_key_here"
    app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///management_app.sqlite3"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(staff_bp)
    db.init_app(app)
    with app.app_context():
        db.create_all()
        seed_database()
        
    return app

app=create_app()

if __name__ == '__main__':
    app.run(debug=True)


