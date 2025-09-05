from sqlalchemy import Column,Integer,String,DateTime, func
from .database import Base

class Customer(Base):
    __tablename__="customers"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100))
    email=Column(String(100),unique=True,index=True)
    password=Column(String(200))
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    dob=Column(DateTime(timezone=True))
    profile_pic=Column(String(200))
    mobile=Column(String(12))
    address=Column(String(500))