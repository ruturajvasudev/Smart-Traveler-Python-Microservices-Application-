from fastapi import APIRouter,HTTPException, Depends,File,UploadFile,Form

from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Package
from app.schemas import PackageOut
from app import crud, schemas,database,crud


router = APIRouter()

@router.post("/packages/", response_model=schemas.PackageOut)
def add_package(package: schemas.PackageCreate, db: Session = Depends(get_db)):
    return crud.create_package(db, package)


@router.post("/packages/images")
async def upload_image(
    package_id: int = Form(...),
    main_image: int = Form(...),
    image_file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    return crud.add_image(db, package_id, main_image, image_file)


@router.post("/packages/{package_id}/tags")
def add_tag(package_id: int, tag: schemas.TagAttachRequest, db: Session = Depends(get_db)):
    return crud.attach_tag(db, package_id, tag.tag_name)

@router.get("/packages/{package_id}")
def get_package_byId(package_id: int, db: Session = Depends(get_db)):
    package=crud.get_package_by_id(db,package_id)
    if not package:
        raise HTTPException(status_code=404,detail="package not found")
    return package

@router.get("/packages", response_model=list[PackageOut])
def list_packages(db: Session = Depends(get_db)):
    packages = db.query(Package).all()
    return packages

@router.put("/packages/{package_id}", response_model=PackageOut)
def update_package_route(package_id: int, package_data: schemas.PackageUpdate, db: Session = Depends(get_db)):
    updated = crud.update_package(db, package_id, package_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Package not found")
    return updated


@router.post("/enquiry",response_model=schemas.EquiryOut)
def create_enquiry(enquiry:schemas.EnquiryCreate,db:Session=Depends(get_db)):
    return crud.create_enquiry(db,enquiry)

@router.get("/enquiry",response_model=list[schemas.EquiryOut])
def read_enquiries(skip:int=0,limit:int=10,db:Session=Depends(get_db)):
    return crud.get_enquiries(db,skip=skip,limit=limit)

@router.post("/bookings",response_model=schemas.BookingOut)
def booking_contact(booking:schemas.BookingCreate,db:Session=Depends(get_db)):
    print("📦 Received booking:", booking.dict())   # 👈 check what came in

    return crud.create_booking(db,booking)