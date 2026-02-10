from flask import Blueprint, jsonify
from flask import request

from src.service.registration_service import RegistrationService

auth_blueprint = Blueprint('auth', __name__)

@auth_blueprint.route('/auth', methods=['POST'])
def auth():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')
    phone_number = data.get('phone_number')
    ghanian_number = data.get('ghanian_number')

    service = RegistrationService()
    registration = service.validate_user(name, email,password,phone_number, ghanian_number)

    data = {
        "name": registration.name,
        "email": registration.email,
        "password": registration.password,
        "phone_number": registration.phone_number,
        "ghanian_number": registration.ghanian_number,
    }
    if not registration:
        return jsonify({'message': 'Invalid credentials'}), 401
    return jsonify(data), 201

