from flask import Flask, jsonify
from config.db import db
from flask_migrate import Migrate 
from sqlalchemy import text
from services.scheduler import generate_schedule, last_generated_schedule
from models import Staff, Shift

# ✅ Initialize Flask app first
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:ayman123456@localhost:3306/shift_scheduling'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)
migrate = Migrate(app, db)
app.app_context().push()

# ✅ Register Blueprints after app is defined
from routes.staff_api import staff_bp
from routes.shift_api import shift_bp
app.register_blueprint(staff_bp)
app.register_blueprint(shift_bp)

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
        Shift.query.delete()
        db.session.commit()

        staff_objs = Staff.query.all()
        staff_lookup = {s.name: s.id for s in staff_objs}
        staff_list = list(staff_lookup.keys())

        shift_types = ['Day', 'Night']
        days = 3
        result = generate_schedule(staff_list, shift_types, days)

        for item in result:
            shift = Shift(
                day=item['day'],
                shift_type=item['shift'],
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
