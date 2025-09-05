# app/routers/tags.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models import Tag, Package, PackageTag
from app.schemas import TagOut, TagSearchOut, TagAttachNames

router = APIRouter(prefix="/tags", tags=["Tags"])

@router.get("/search", response_model=list[TagSearchOut])
def search_tags(q: str, db: Session = Depends(get_db)):
    # Case-insensitive contains match; MySQL is usually case-insensitive by collation,
    # using lower() keeps it consistent across DBs.
    q_normalized = q.strip()
    if not q_normalized:
        return []
    results = (
        db.query(Tag)
        .filter(func.lower(Tag.name).like(f"%{q_normalized.lower()}%"))
        .order_by(Tag.name.asc())
        .limit(10)
        .all()
    )
    return results

@router.post("/packages/{package_id}/attach", response_model=list[TagOut])
def attach_tags_to_package(package_id: int, payload: TagAttachNames, db: Session = Depends(get_db)):
    pkg = db.get(Package, package_id)
    if not pkg:
        raise HTTPException(status_code=404, detail="Package not found")

    attached: list[Tag] = []
    seen = set()

    for raw in payload.names:
        name = raw.strip()
        if not name:
            continue
        key = name.lower()
        if key in seen:
            continue
        seen.add(key)

        # find or create tag
        tag = db.query(Tag).filter(func.lower(Tag.name) == key).first()
        if not tag:
            tag = Tag(name=name)
            db.add(tag)
            db.flush()  # get tag.id without full commit

        # link if not already linked
        exists = (
            db.query(PackageTag)
            .filter(PackageTag.package_id == package_id, PackageTag.tag_id == tag.id)
            .first()
        )
        if not exists:
            db.add(PackageTag(package_id=package_id, tag_id=tag.id))

        attached.append(tag)

    db.commit()
    return attached

@router.get("/packages/{package_id}", response_model=list[TagOut])
def get_tags_for_package(package_id: int, db: Session = Depends(get_db)):
    pkg = db.get(Package, package_id)
    if not pkg:
        raise HTTPException(status_code=404, detail="Package not found")

    tags = (
        db.query(Tag)
        .join(PackageTag, PackageTag.tag_id == Tag.id)
        .filter(PackageTag.package_id == package_id)
        .order_by(Tag.name.asc())
        .all()
    )
    return tags
