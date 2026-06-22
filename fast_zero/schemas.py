from pydantic import BaseModel, EmailStr


class Message(BaseModel):  # Must be followed.
    message: str


class UserSchema(BaseModel):  # To post my users
    username: str
    email: EmailStr  # Requires pydantic[email] in poetry
    password: str


class UserPublic(BaseModel):  # To post my users
    username: str
    email: EmailStr