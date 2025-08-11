from flask import Blueprint, request, jsonify
from models.staff import Staff
from config.db import db

staff_bp = Blueprint('staff_bp', __name__)

@staff_bp.route('/staff', methods=['GET'])
def get_all_staff():
    return jsonify([s.to_dict() for s in Staff.query.all()])

@staff_bp.route('/staff/<int:id>', methods=['GET'])
def get_staff(id):
    staff = Staff.query.get_or_404(id)
    return jsonify(staff.to_dict())

@staff_bp.route('/staff', methods=['POST'])
def create_staff():
    data = request.get_json()
    staff = Staff(**data)
    db.session.add(staff)
    db.session.commit()
    return jsonify(staff.to_dict()), 201

@staff_bp.route('/staff/<int:id>', methods=['PUT'])
def update_staff(id):
    staff = Staff.query.get_or_404(id)
    data = request.get_json()
    for key, value in data.items():
        setattr(staff, key, value)
    db.session.commit()
    return jsonify(staff.to_dict())

@staff_bp.route('/staff/<int:id>', methods=['DELETE'])
def delete_staff(id):
    staff = Staff.query.get_or_404(id)
    db.session.delete(staff)
    db.session.commit()
    return jsonify({'message': 'Staff deleted'})
