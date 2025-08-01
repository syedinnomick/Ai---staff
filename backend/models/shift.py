from config.db import db

class Shift(db.Model):
    __tablename__ = 'shifts'

    id = db.Column(db.Integer, primary_key=True)
    day = db.Column(db.Integer, nullable=False)
    shift_type = db.Column(db.String(50), nullable=False)  # e.g., Day, Night
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=False)

    staff = db.relationship("Staff", backref="shifts")

    def __repr__(self):
        return f"<Shift {self.day} - {self.shift_type} - Staff ID: {self.staff_id}>"
