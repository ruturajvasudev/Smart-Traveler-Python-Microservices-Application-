from sqlalchemy.orm import Session, joinedload
from fastapi import UploadFile
import os

from app import models
from app.models import Package, PackageImage, Tag, PackageTag,Enquiry,booking
from app.schemas import PackageCreate, PackageImageCreate, PackageUpdate,EnquiryCreate,BookingCreate


def create_package(db: Session, package: PackageCreate):
    db_package = Package(
        title=package.title,
        subheading=package.subheading,
        description=package.description,
        start_date=package.start_date,
        end_date=package.end_date,
        last_reg_date=package.last_reg_date,
        number_days=package.number_days,
        number_nights=package.number_nights,
        source=package.source,
        destination=package.destination,
        price=package.price,
        size=package.size,
        status=package.status,
        created_by=package.created_by if package.created_by is not None else 4  # default admin ID
    )
    db.add(db_package)
    db.commit()
    db.refresh(db_package)
    return db_package


def update_package(db: Session, package_id: int, package_data: PackageUpdate):
    package = db.query(Package).filter(Package.id == package_id).first()
    if not package:
        return None

    update_data = package_data.dict(exclude_unset=True)
    update_data.pop("created_by", None)  # 🔒 Prevent overwriting

    for field, value in update_data.items():
        setattr(package, field, value)

    db.commit()
    db.refresh(package)
    return package


def get_package_by_id(db: Session, package_id: int):
    return db.query(Package).options(
        joinedload(Package.images),
        joinedload(Package.tag_links).joinedload(PackageTag.tag)
    ).filter(Package.id == package_id).first()


def get_packages(db: Session):
    return db.query(Package).options(
        joinedload(Package.images),
        joinedload(Package.tag_links).joinedload(PackageTag.tag)
    ).all()


def add_image(db: Session, package_id: int, main_image: int, image_file: UploadFile):
    upload_dir = "app/static/images"
    os.makedirs(upload_dir, exist_ok=True)

    file_path = os.path.join(upload_dir, image_file.filename)
    with open(file_path, "wb") as f:
        f.write(image_file.file.read())

    db_image = PackageImage(
        package_id=package_id,
        image_name=image_file.filename,
        main_image=main_image
    )
    db.add(db_image)
    db.commit()
    db.refresh(db_image)
    return db_image


def attach_tag(db: Session, package_id: int, tag_name: str):
    tag = db.query(Tag).filter(Tag.name == tag_name).first()
    if not tag:
        tag = Tag(name=tag_name)
        db.add(tag)
        db.commit()
        db.refresh(tag)

    db_tag = PackageTag(package_id=package_id, tag_id=tag.id)
    db.add(db_tag)
    db.commit()
    return {"message": "Tag attached successfully"}


def create_enquiry(db:Session,enquiry:EnquiryCreate):
    db_enquiry=Enquiry(**enquiry.dict())
    db.add(db_enquiry)
    db.commit()
    db.refresh(db_enquiry)
    return db_enquiry

def get_enquiries(db:Session,skip:int=0,limit:int=10):
    return db.query(Enquiry).offset(skip).limit(limit).all()

def create_booking(db:Session,booking:BookingCreate):
    book=models.booking(**booking.dict(by_alias=False))
    db.add(book)
    db.commit()
    db.refresh(book)
    return book

def get_bookings(db:Session,skip:int=0,limit:int=10):
    return db.query(booking).offset(skip).limit(limit).all()


