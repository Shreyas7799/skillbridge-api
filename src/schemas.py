from pydantic import BaseModel, EmailStr

# AUTH
class SignupSchema(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str


class LoginSchema(BaseModel):
    email: EmailStr
    password: str


# BATCH
class BatchCreateSchema(BaseModel):
    name: str
    institution_id: int


# SESSION
class SessionCreateSchema(BaseModel):
    title: str
    date: str
    start_time: str
    end_time: str
    batch_id: int


# ATTENDANCE
class AttendanceSchema(BaseModel):
    session_id: int
    status: str
