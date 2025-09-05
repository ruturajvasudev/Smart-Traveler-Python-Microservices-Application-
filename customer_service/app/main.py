from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import os
from fastapi import BackgroundTasks
from .utils.email import send_welcome_email
from . import models, schemas, crud, database

app = FastAPI(title="Customer Service")


from fastapi.templating import Jinja2Templates

# Template engine setup
templates = Jinja2Templates(directory="app/templates")

# GET route to serve register.html
@app.get("/register", response_class=HTMLResponse)
def get_register_page(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

@app.get("/login",response_class=HTMLResponse)
def get_login_page(request:Request):
    return templates.TemplateResponse("login.html",{"request":request})


# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create uploads folder if not exists
UPLOAD_DIR = "app/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Serve uploaded images
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

# Create tables
models.Base.metadata.create_all(bind=database.engine)

# DB dependency
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


#  JSON-based registration (no image)
@app.post("/register", response_model=schemas.CustomerResponse)
def register(customer: schemas.CustomerCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.Customer).filter(models.Customer.email == customer.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_customer(db, customer)

# Login

@app.post("/login", response_class=HTMLResponse)
def login(customer: schemas.CustomerLogin, db: Session = Depends(get_db)):
    auth_user = crud.authenticate_customer(db, customer.email, customer.password)
    if not auth_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return auth_user


@app.post("/login_form",response_class=HTMLResponse)
def login_form(
    request:Request,
    email:str=Form(...),
    password:str=Form(...),
    db:Session=Depends(get_db)
):
    auth_user=crud.authenticate_customer(db,email,password)
    if not auth_user:
        return templates.TemplateResponse("login.html",{
            "request":request,
            "error":"Invalid credentials"
    
        })
    return HTMLResponse(content=f"<h3>Welcome,{auth_user.name}!</h3>")




#  Form-based registration with image upload
@app.post("/register-with-image", response_model=schemas.CustomerResponse)
async def register_with_image(
    background_tasks:BackgroundTasks,
    name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    mobile: str = Form(...),
    dob: str = Form(None),
    created_at: str = Form(None),
    address: str = Form(None),
    profile_pic: UploadFile = File(None),
    db: Session = Depends(get_db)

):
    # Check for existing email
    existing = db.query(models.Customer).filter(models.Customer.email == email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Save image if provided
    filename = None
    if profile_pic:
        filename = f"{email.replace('@', '_')}_{profile_pic.filename}"
        file_path = os.path.join(UPLOAD_DIR, filename)
        with open(file_path, "wb") as f:
            f.write(await profile_pic.read())

    # Create customer
    customer_data = schemas.CustomerCreate(
        name=name,
        email=email,
        password=password,
        mobile=mobile,
        dob=dob,
        created_at=created_at,
        address=address,
        profile_pic=filename
    )
    background_tasks.add_task(send_welcome_email, to_email=email, name=name)
    return crud.create_customer(db, customer_data)
