from flask import Flask
from config.db import db
from sqlalchemy import text
from services.scheduler import generate_schedule  # ✅ Moved up

app = Flask(__name__)

# ✅ Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:ayman123456@localhost:3306/shift_scheduling'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# ✅ Initialize and connect DB
db.init_app(app)
app.app_context().push()

# ✅ Root route to test DB connection
@app.route('/')
def home():
    try:
        db.session.execute(text('SELECT 1'))
        return "Database connected successfully ✅"
    except Exception as e:
        return f"Database connection failed ❌: {str(e)}"

# ✅ Scheduling route
@app.route('/generate-schedule')
def test_schedule():
    staff_list = ['Alice', 'Bob', 'Charlie']
    shift_types = ['Morning', 'Night']
    days = 3

    schedule = generate_schedule(staff_list, shift_types, days)
    return {'schedule': schedule}, 200

# ✅ Run the app
if __name__ == '__main__':
    print("🚀 Launching Flask backend...")
    app.run(debug=True)
