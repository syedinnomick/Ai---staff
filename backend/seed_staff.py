from config.db import db
from models import Staff
from flask import Flask

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:ayman123456@localhost:3306/shift_scheduling'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    # Drop and recreate tables (optional for dev reset)
    db.drop_all()
    db.create_all()

    # Seed dummy staff
    staff_members = [
        Staff(name="Alice", role="Nurse"),
        Staff(name="Bob", role="Doctor"),
        Staff(name="Charlie", role="Technician"),
        Staff(name="David", role="Surgeon"),
    ]

    db.session.bulk_save_objects(staff_members)
    db.session.commit()
    print("✅ Dummy staff inserted successfully.")
