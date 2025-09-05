from pydantic import BaseModel,EmailStr
from typing import Optional
from datetime import datetime

class CustomerBaseClass(BaseModel):
    name:str
    email:EmailStr
    mobile:str
    profile_pic:Optional[str]=None
    address:Optional[str]=None
    dob:Optional[datetime]=None

class CustomerLogin(BaseModel):
    email:EmailStr
    password:str

class CustomerCreate(CustomerBaseClass):
    password:str

class CustomerResponse(BaseModel):
    id:int
    name:str
    email:EmailStr
    mobile:str
    profile_pic:str
    dob:datetime
    created_at:datetime
    address:str

    class Config:
        from_attributes=True

