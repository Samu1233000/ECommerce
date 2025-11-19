from pydantic import BaseModel, EmailStr, constr

# Request schema for signup
class UserCreate(BaseModel):
    email: EmailStr
    password: constr(min_length=6)


# Response schema
class UserResponse(BaseModel):
    id: int
    email: EmailStr

    class Config:
        orm_mode = True