from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
import crud, schemas

router = APIRouter(prefix="/packages", tags=["Packages"])


@router.post("/", response_model=schemas.PackageResponse)
def add_package(package: schemas.PackageCreate, db: Session = Depends(get_db)):
    return crud.create_package(db, package)


@router.get("/", response_model=list[schemas.PackageResponse])
def list_packages(db: Session = Depends(get_db)):
    return crud.get_packages(db)
