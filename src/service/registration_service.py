import re
from src.exceptions.all_exceptions import (
    InvalidEmailException,
    InvalidPasswordException,
    InvalidNameException,
    InvalidPhoneNumberException, InvalidSemicolonEmailException
)
from src.model.registration import Registration
from src.database.database import db
import phonenumbers


class RegistrationService:

    def validate_user(self, name, email, password, phone_number, ghanian_number):
        number_pattern = r"^\d{10}$"
        if not re.fullmatch(number_pattern, phone_number):
            raise InvalidPhoneNumberException("Invalid phone number")

        email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        if not re.fullmatch(email_pattern, email):
            raise InvalidEmailException("Your email address is invalid.")

        password_pattern = r"^.{8,}$"
        if not re.fullmatch(password_pattern, password):
            raise InvalidPasswordException("Your password is invalid.")

        if not str.isalpha(name[0]):
            raise InvalidNameException("Your name must start with a letter.")

        ghana_phone_pattern = r"^(?:\+233|233|0)?[25][0-9]{9}$"
        if not re.fullmatch(ghana_phone_pattern, ghanian_number):
            raise InvalidPhoneNumberException("Invalid phone number.")

        existing_email = Registration.query.filter_by(email=email).first()
        if existing_email:
            raise InvalidEmailException("Email already exists.")

        registration = Registration(
            name=name,
            email=email,
            password=password,
            phone_number=phone_number,
            ghanian_number=ghanian_number
        )
        db.session.add(registration)
        db.session.commit()

        return registration




