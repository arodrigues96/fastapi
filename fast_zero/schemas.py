from pydantic import BaseModel, EmailStr


class Message(BaseModel):  # Must be followed.
    message: str


class UserSchema(BaseModel):  # To post my users
    username: str
    email: EmailStr  # Requires pydantic[email] in poetry
    password: str


class UserDB(UserSchema):  # Herda from UserSchema
    id: int


class UserPublic(BaseModel):  # To post my users
    id: int
    username: str
    email: EmailStr


class UserList(BaseModel):
    users: list[UserPublic]
