from app.database import Base
from sqlalchemy import Column, Integer, String, Text, ForeignKey, TIMESTAMP, func, Date
from sqlalchemy.orm import relationship

class Enquiry(Base):
    __tablename__="enquiries"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100),nullable=False)
    phone=Column(String(100),nullable=False)
    time=Column(String(100),nullable=False)
    message=Column(String(500),nullable=True)


    
    
    

    

class Package(Base):
    __tablename__ = "packages"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    subheading = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    last_reg_date = Column(Date, nullable=False)
    number_days = Column(Integer, nullable=False)
    number_nights = Column(Integer, nullable=False)
    source = Column(String(100), nullable=False)
    destination = Column(String(100), nullable=False)
    created_by = Column(Integer, nullable=False, default=4)
    created_at = Column(TIMESTAMP, server_default=func.now())
    price = Column(Integer, nullable=False)
    size = Column(Integer, nullable=False)
    status = Column(String(100), nullable=False, default="Active")

    images = relationship("PackageImage", back_populates="package", cascade="all, delete")
    tag_links = relationship("PackageTag", back_populates="package", cascade="all, delete")

    @property
    def tags(self):
        return [link.tag for link in self.tag_links]


class PackageImage(Base):
    __tablename__ = "package_images"

    id = Column(Integer, primary_key=True, index=True)
    package_id = Column(Integer, ForeignKey("packages.id"))
    image_name = Column(String(255), nullable=False)
    main_image = Column(Integer, default=0)

    package = relationship("Package", back_populates="images")


class Tag(Base):
    __tablename__ = "tags"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)

    tag_links = relationship("PackageTag", back_populates="tag", cascade="all, delete")


class PackageTag(Base):
    __tablename__ = "package_tags"

    package_id = Column(Integer, ForeignKey("packages.id"), primary_key=True)
    tag_id = Column(Integer, ForeignKey("tags.id"), primary_key=True)

    package = relationship("Package", back_populates="tag_links")
    tag = relationship("Tag", back_populates="tag_links")


class booking(Base):
    __tablename__="booking"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100),nullable=False)
    phone=Column(String(100),nullable=False)
    email=Column(String(100),nullable=False)
    children=Column(String(50),nullable=False)
    adult=Column(String(50),nullable=False)
    message=Column(String(500),nullable=False)
    packageId=Column(Integer,ForeignKey("packages.id"))


