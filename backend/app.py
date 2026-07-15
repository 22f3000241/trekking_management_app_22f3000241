from flask import Flask

from extensions import db

from models import *

from seed import seed_database


app=None

def create_app():
    app=Flask(__name__)
    app.secret_key="your_secret_key_here"
    app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///management_app.sqlite3"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)
    with app.app_context():
        db.create_all()
        seed_database()
        
    return app

app=create_app()



if __name__ == '__main__':
    app.run(debug=True)