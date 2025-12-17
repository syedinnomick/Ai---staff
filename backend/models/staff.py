from config.db import db

class Staff(db.Model):
    __tablename__ = 'staff'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(50))
    department = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    skills = db.Column(db.String(200))
    availability = db.Column(db.String(100))
    fatigue_score = db.Column(db.Integer)
    max_hours_per_week = db.Column(db.Integer)
    on_call = db.Column(db.Boolean)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "role": self.role,
            "department": self.department,
            "email": self.email,
            "skills": self.skills,
            "availability": self.availability,
            "fatigue_score": self.fatigue_score,
            "max_hours_per_week": self.max_hours_per_week,
            "on_call": self.on_call
        }
