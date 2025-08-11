from config.db import db
from datetime import date, time

class Shift(db.Model):
    __tablename__ = 'shifts'

    id = db.Column(db.Integer, primary_key=True)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'))
    date = db.Column(db.Date)
    start_time = db.Column(db.Time)
    end_time = db.Column(db.Time)
    generated_by = db.Column(db.String(50))
    checked_in = db.Column(db.Boolean)
    replacement_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=True)
    department = db.Column(db.String(100))

    def to_dict(self):
        return {
            "id": self.id,
            "staff_id": self.staff_id,
            "date": self.date.strftime("%Y-%m-%d") if self.date else None,
            "start_time": self.start_time.strftime("%H:%M:%S") if self.start_time else None,
            "end_time": self.end_time.strftime("%H:%M:%S") if self.end_time else None,
            "generated_by": self.generated_by,
            "checked_in": self.checked_in,
            "replacement_id": self.replacement_id,
            "department": self.department
        }
