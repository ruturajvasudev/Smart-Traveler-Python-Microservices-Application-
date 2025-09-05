from pydantic import BaseModel,field_serializer,Field
from typing import List, Optional
from datetime import date




class TagCreate(BaseModel):
    name: str


class PackageCreate(BaseModel):
    title: str
    subheading: Optional[str] = None
    description: Optional[str] = None
    start_date: date
    end_date: date
    number_days: int
    number_nights:int
    last_reg_date:date
    source: str
    price:int
    size:int
    destination: str
    created_by: Optional[int] = None  # defaulted in backend
    status:str
    
    class Config:
        orm_mode = True


class PackageUpdate(BaseModel):
    title: Optional[str]
    subheading: Optional[str]
    description: Optional[str]
    start_date: Optional[date]
    end_date: Optional[date]
    number_days: Optional[int]
    number_nights: Optional[int]
    last_reg_date: Optional[date]
    source: Optional[str]
    destination: Optional[str]
    price: Optional[int]
    size: Optional[int]
    status: Optional[str]

    class Config:
        from_attributes = True

class TagOut(BaseModel):
    id: int
    name: str

    class Config:
        form_attributes=True

class PackageResponse(BaseModel):
    id: int
    title: str
    subheading: Optional[str]
    description: Optional[str]
    start_date: date
    end_date: date
    number_days: int
    number_nights: int
    last_reg_date: date
    source: str
    destination: str
    price: int
    size: int
    status: str
    created_by: int

    class Config:
        orm_mode = True


class PackageImageCreate(BaseModel):
    package_id:int
    image_name:str
    main_image:bool=False

class TagAttachRequest(BaseModel):
    package_id:int
    tags:List[int]

class TagSearchOut(TagOut):
    pass

class TagAttachNames(BaseModel):
    names: List[str]  # tag names to attac

class PackageImageOut(BaseModel):
    id:int
    image_name:str
    main_image:int
    class Config:from_attributes=True

class PackageOut(BaseModel):
    id: int
    title: str
    subheading: Optional[str]
    description: Optional[str]
    start_date: date
    end_date: date
    number_days: int
    number_nights: int
    source: str
    destination: str
    price: int
    size: int
    last_reg_date: date
    status: str
    
    images: List[PackageImageOut] = []
    tags: List[TagOut] = []   # ✅ This works now

    class Config:
        from_attributes = True



#Enquires section started
class EnquiryCreate(BaseModel):
    name:str
    phone:str
    message:Optional[str]=None
    time:Optional[str]=None

class EquiryOut(BaseModel):
    id:int
    name:str
    phone:str
    message:Optional[str]=None
    time:Optional[str]=None

    class Config:
        orm_mode=True

#Enquires section ended

#Booking section start

class BookingCreate(BaseModel):
    name:str
    phone:str
    adult:str
    children:str
    email:str
    message:Optional[str]=None
    packageId:int

class BookingOut(BaseModel):
    id:int
    name:str
    phone:str
    adult:str
    children:str
    email:str
    message:Optional[str]=None
    packageId:int=Field(alias="packageId")

    class Config:
        orm_mode=True

#Booking section ends
