from config.db import db

class Staff(db.Model):
    __tablename__ = 'staff'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(50), nullable=True)  # Optional: doctor, nurse, etc.

    def __repr__(self):
        return f"<Staff {self.name}>"
