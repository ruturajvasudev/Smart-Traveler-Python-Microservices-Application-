from sqlalchemy.orm import Session

from . import models,schemas

from passlib.context import CryptContext

pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")

def hash_password(password:str):
    return pwd_context.hash(password)

def verify_password(plain_password,hashed_password):
    return pwd_context.verify(plain_password,hashed_password)

def create_customer(db:Session,customer:schemas.CustomerCreate):
    db_user=models.Customer(
        name=customer.name,
        email=customer.email,
        password=hash_password(customer.password),
        mobile=customer.mobile,
        dob=customer.dob,
        profile_pic=customer.profile_pic if customer.profile_pic else None,
        address=customer.address if customer.address else None
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_customer(db:Session,email:str,password:str):
    customer=db.query(models.Customer).filter(models.Customer.email==email).first()
    if not customer:
        return False
    if not verify_password(password,customer.password):
        return False
    
    return customer