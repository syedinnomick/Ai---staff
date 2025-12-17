from flask import Blueprint, request, jsonify
from models.shift import Shift
from config.db import db

shift_bp = Blueprint('shift_bp', __name__)

# ✅ Get all shifts
@shift_bp.route('/shifts', methods=['GET'])
def get_all_shifts():
    return jsonify([s.to_dict() for s in Shift.query.all()])

# ✅ Get a shift by ID
@shift_bp.route('/shifts/<int:id>', methods=['GET'])
def get_shift(id):
    shift = Shift.query.get_or_404(id)
    return jsonify(shift.to_dict())

# ✅ Create new shift
@shift_bp.route('/shifts', methods=['POST'])
def create_shift():
    data = request.get_json()
    shift = Shift(**data)
    db.session.add(shift)
    db.session.commit()
    return jsonify(shift.to_dict()), 201

# ✅ Update shift
@shift_bp.route('/shifts/<int:id>', methods=['PUT'])
def update_shift(id):
    shift = Shift.query.get_or_404(id)
    data = request.get_json()
    for key, value in data.items():
        setattr(shift, key, value)
    db.session.commit()
    return jsonify(shift.to_dict())

# ✅ Delete shift by ID
@shift_bp.route('/shifts/<int:id>', methods=['DELETE'])
def delete_shift(id):
    shift = Shift.query.get_or_404(id)
    db.session.delete(shift)
    db.session.commit()
    return jsonify({"message": f"Shift {id} deleted successfully"}), 200

# ✅ Bulk delete null-value shifts
@shift_bp.route('/shifts/cleanup', methods=['DELETE'])
def cleanup_null_shifts():
    deleted_count = Shift.query.filter(
        (Shift.date.is_(None)) |
        (Shift.start_time.is_(None)) |
        (Shift.end_time.is_(None)) |
        (Shift.department.is_(None))
    ).delete(synchronize_session=False)

    db.session.commit()
    return jsonify({"message": f"{deleted_count} null-value shifts deleted ✅"}), 200
