#Populate database with initial data.
from extensions import db
from models import *
from werkzeug.security import generate_password_hash
from datetime import date

def create_admin():
    if db.session.query(User).filter_by(role="admin").first() is None:
        admin=User(name="Manuel Augustine",email="admin27@gmail.com",password=generate_password_hash("admin123"),role="admin")
        db.session.add(admin)
        db.session.commit()

def create_staff():
    if db.session.query(User).filter_by(role="staff").count()==0:
        staff_members=[ User(name="Rahul Mangoottathil",email="rahul_mango9@gmail.com",password=generate_password_hash("staff123"),role="staff",contact_number="98476544333",experience_years=5,specialization="Mountain Guide")
        ,User(name="Gurpreet Singh Ram Raheem",email="gursingh_rara10@gmail.com",password=generate_password_hash("staff456"),role="staff",contact_number="98474444333",experience_years=5,specialization="Trek Expert")
        ,User(name="Bill Dahmer",email="strike_first01@gmail.com",password=generate_password_hash("staff789"),role="staff",contact_number="98476999333",experience_years=5,specialization="Rock Climbing") ]
        db.session.add_all(staff_members)
        db.session.commit()


def create_sample_treks():
    
    if Trek.query.count() == 0 :

        guides=User.query.filter_by(role="staff").all()

        treks=[
            Trek(name="Munnar Hills Trek",location="Munnar,Kerala",difficulty="Moderate",duration_days=2,total_slots=20,available_slots=20,status="OPEN",start_date=date(2026,10,27),end_date=date(2026,10,29),assigned_staff_id=guides[0].id),

            Trek(name="Wayanad Forest Trek",location="Wayanad, Kerala",difficulty="Hard",duration_days=3,total_slots=20,available_slots=20,status="OPEN",start_date=date(2026,11,1),end_date=date(2026,11,3),assigned_staff_id=guides[1].id),

            Trek(name="Agasthyakoodam Trek",location="Thiruvananthapuram, Kerala",difficulty="Hard",duration_days=4,total_slots=10,available_slots=10,status="OPEN",start_date=date(2026, 11, 15),end_date=date(2026, 11, 19),assigned_staff_id=guides[2].id
            ),


            Trek(
                name="Chembra Peak Trek",location="Wayanad, Kerala",
                difficulty="Easy",
                duration_days=1,
                total_slots=30,
                available_slots=30,
                status="OPEN",
                start_date=date(2026, 12, 1),
                end_date=date(2026, 12, 2),
                assigned_staff_id=guides[0].id
            ),

            Trek(
                name="Silent Valley Trek",
                location="Palakkad, Kerala",
                difficulty="Moderate",
                duration_days=2,
                total_slots=25,
                available_slots=25,
                status="OPEN",
                start_date=date(2026, 12, 10),
                end_date=date(2026, 12, 12),
                assigned_staff_id=guides[1].id
            )
            ]
        
        db.session.add_all(treks)
        db.session.commit()


def create_trekkers():
    if User.query.filter_by(role="trekker").count() == 0:
        trekkers = [
            User(
                name="John Trekker",
                email="john@gmail.com",
                password=generate_password_hash("trekker123"),
                role="trekker",
                contact_number="9876543210"
            ),
            User(
                name="Alice Trekker",
                email="alice@gmail.com",
                password=generate_password_hash("trekker456"),
                role="trekker",
                contact_number="9876543211"
            )
        ]

        db.session.add_all(trekkers)
        db.session.commit()


# manager function 
def seed_database():
    create_admin()
    create_staff()
    create_sample_treks()
    create_trekkers()