from flask import Flask, jsonify
from config.db import db
from sqlalchemy import text
from services.scheduler import generate_schedule
from models import Staff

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
        # ✅ Load staff names dynamically from DB
        staff_list = [staff.name for staff in Staff.query.all()]
        shift_types = ['Day', 'Night']
        days = 3

        result = generate_schedule(staff_list, shift_types, days)
        return jsonify(result), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
