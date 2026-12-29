from pydantic import BaseModel, EmailStr, constr, field_validator

class RegisterSchema(BaseModel):
    email: EmailStr
    password: constr(min_length=8)
    full_name: str

    @field_validator("full_name")
    @classmethod
    def name_must_be_letters(cls, v):
        if not v.replace(" ", "").isalpha():
            raise ValueError("Name must contain only letters")
        return v

class LoginSchema(BaseModel):
    email: EmailStr
    password: str
