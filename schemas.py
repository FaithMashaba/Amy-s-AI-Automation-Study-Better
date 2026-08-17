from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    fullname: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class DocumentResponse(BaseModel):
    id: int
    filename: str
    summary: str
    keywords: str
    quiz: str

    class Config:
        from_attributes = True