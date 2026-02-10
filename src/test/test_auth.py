import pytest
from flask import Flask

from src.exceptions.all_exceptions import (
    InvalidEmailException,
    InvalidPasswordException,
    InvalidNameException,
    InvalidPhoneNumberException
)
from src.routes.route import auth_blueprint
from src.database.database import db
from src.service.registration_service import RegistrationService

class TestAuthentication:
    @pytest.fixture
    def app(self):
        app = Flask(__name__)
        app.config["TESTING"] = True
        app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

        db.init_app(app)
        app.register_blueprint(auth_blueprint)

        with app.app_context():
            db.create_all()
            yield app
            db.drop_all()

    @pytest.fixture
    def client(self, app):
        return app.test_client()

    def test_auth_route(self, client):
        response = client.post("/auth", json={
            "name": "Feyi",
            "email": "feyiigbowu@gmail.com",
            "password": "User123!.",
            "phone_number": "0905329367",
            "ghanian_number": "+233541234567"
        })
        assert response.status_code == 201
        data = response.get_json()
        assert data["name"] == "Feyi"
        assert data["email"] == "feyiigbowu@gmail.com"
        assert data["phone_number"] == "0905329367"
        assert data["ghanian_number"] == "+233541234567"

    def test_that_wrong_name_input_raises_error(self):
        service = RegistrationService()
        with pytest.raises(InvalidNameException) as exc_info:
            service.validate_user(
                name="3eyi",
                email="feyiigbowu@gmail.com",
                password="User123!.",
                phone_number="0905329367",
                ghanian_number="+233541234567"
            )
        assert "Your name must start with a letter." in str(exc_info.value)

    def test_that_wrong_phone_number_raises_error(self):
        service = RegistrationService()
        with pytest.raises(InvalidPhoneNumberException) as exc_info:
            service.validate_user(
                name="Feyi",
                email="feyiigbowu@gmail.com",
                password="User123!.",
                phone_number="09053293671",
                ghanian_number="+233541234567"
            )
        assert "Invalid phone number" in str(exc_info.value)

    def test_that_wrong_password_raises_error(self):
        service = RegistrationService()
        with pytest.raises(InvalidPasswordException) as exc_info:
            service.validate_user(
                name="Feyi",
                email="feyiigbowu@gmail.com",
                password="jjj",
                phone_number="0905329367",
                ghanian_number="+233541234567"
            )
        assert "Your password is invalid" in str(exc_info.value)

    def test_that_wrong_email_raises_error(self):
        service = RegistrationService()
        with pytest.raises(InvalidEmailException) as exc_info:
            service.validate_user(
                name="Feyi",
                email="feyi",
                password="User123!.",
                phone_number="0905329367",
                ghanian_number="+233541234567"
            )
        assert "Your email address is invalid" in str(exc_info.value)


    def test_for_ghanian_number(self):
        service = RegistrationService()
        with pytest.raises(InvalidPasswordException) as exc_info:
            service.validate_user(
                name="Feyi",
                email="feyiigbowu@gmail.com",
                password="jjj",
                phone_number="0905329367",
                ghanian_number="+233541234567"
            )
        assert "Your password is invalid" in str(exc_info.value)


    def test_that_semicolon_email_wont_throw_error(self):
        service = RegistrationService()
        with pytest.raises(InvalidPasswordException) as exc_info:
            service.validate_user(
                name="Feyi",
                email="___________@semicolon.africa",
                password="111",
                phone_number="0905329367",
                ghanian_number="+233541234567"
            )
        assert "Your password is invalid" in str(exc_info.value)







