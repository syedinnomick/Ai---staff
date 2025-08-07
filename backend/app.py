from flask import Flask, jsonify
from config.db import db
from sqlalchemy import text
from services.scheduler import generate_schedule, last_generated_schedule
from models import Staff, Shift

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:ayman123456@localhost:3306/shift_scheduling'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)
app.app_context().push()

@app.route('/')
def home():
    try:
        db.session.execute(text('SELECT 1'))
        return "Database connected successfully ✅"
    except Exception as e:
        return f"Database connection failed ❌: {str(e)}"

@app.route('/generate-schedule', methods=['GET'])
def schedule():
    try:
        # Clear existing shifts
        Shift.query.delete()
        db.session.commit()

        # Get staff list from DB
        staff_objs = Staff.query.all()
        staff_lookup = {s.name: s.id for s in staff_objs}
        staff_list = list(staff_lookup.keys())

        shift_types = ['Day', 'Night']
        days = 3

        # Generate schedule
        result = generate_schedule(staff_list, shift_types, days)

        # Save generated schedule to DB
        for item in result:
            shift = Shift(
                day=item['day'],
                shift_type=item['shift'],            # ✅ FIXED FIELD NAME
                staff_id=staff_lookup[item['staff']]
            )
            db.session.add(shift)

        db.session.commit()

        return jsonify({"message": "Schedule generated and saved successfully ✅"})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/view-schedule', methods=['GET'])
def view_schedule():
    if not last_generated_schedule:
        return jsonify({"message": "No schedule has been generated yet."})
    return jsonify(last_generated_schedule)

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
