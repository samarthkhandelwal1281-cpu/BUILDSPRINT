from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Annotated
from datetime import datetime, timedelta

app = FastAPI(title="Campus Connect API")

# ----------------------------
# In-Memory Database
# ----------------------------

feeds = []
events = []
complaints = []
groups = []
users = []

SECRET_KEY = "CHANGE_THIS_TO_A_RANDOM_SECRET_KEY"

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 60

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)

def hash_password(password: str):
    return pwd_context.hash(password)


def verify_password(plain_password, hashed_password):
    return pwd_context.verify(
        plain_password,
        hashed_password
    )

def create_access_token(data: dict):

    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update(
        {"exp": expire}
    )

    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

# ----------------------------
# Models
# ----------------------------

class Feed(BaseModel):
    title: Annotated[str, Field(max_length=70, title='Feed')]
    content: str
    category: str

class Event(BaseModel):
    title: str
    date: str
    venue: str
    description: str

class Complaint(BaseModel):
    title: str
    description: str
    category: str

class Group(BaseModel):
    name: str
    description: str


class User(BaseModel):

    roll_number: str
    name: str
    email: EmailStr
    password: str
    role: str = "student"

    @field_validator("email")
    @classmethod
    def validate_email(cls, value):

        if not value.lower().endswith("@nitrr.ac.in"):
            raise ValueError(
                "Invalid email. Please enter your institute email."
            )

        return value
    

# Register API
@app.post("/register")
def register(user: User):

    for existing in users:

        if existing["email"] == user.email:

            raise HTTPException(
                status_code=400,
                detail="Email already registered."
            )

        if existing["roll_number"] == user.roll_number:

            raise HTTPException(
                status_code=400,
                detail="Roll number already registered."
            )

    new_user = user.model_dump()

    new_user["password"] = hash_password(
        user.password
    )

    users.append(new_user)

    return {
        "message": "Registration Successful"
    }


# LOGIN MODEL
class Login(BaseModel):

    roll_number: str

    email: EmailStr

    password: str


# LOGIN API
@app.post("/login")
def login(data: Login):

    for user in users:

        if (
            user["roll_number"] == data.roll_number
            and user["email"] == data.email
        ):

            if verify_password(
                data.password,
                user["password"]
            ):

                token = create_access_token(
                    {
                        "roll_number": data.roll_number,
                        "role": user["role"]
                    }
                )

                return {
                    "access_token": token,
                    "token_type": "bearer",
                    "role": user["role"]
                }

            raise HTTPException(
                status_code=401,
                detail="Incorrect password"
            )

    raise HTTPException(
        status_code=404,
        detail="User not found"
    )
# ----------------------------
# Home Route
# ----------------------------

@app.get("/")
def home():
    return {"message": "Campus Connect API Running"}

# ----------------------------
# Feed APIs
# ----------------------------

@app.post("/feeds")
def create_feed(feed: Feed):
    feed_id = len(feeds) + 1

    new_feed = {
        "id": feed_id,
        **feed.dict()
    }

    feeds.append(new_feed)

    return {
        "message": "Feed created successfully",
        "data": new_feed
    }

@app.get("/feeds")
def get_feeds():
    return feeds

# ----------------------------
# Event APIs
# ----------------------------

@app.post("/events")
def create_event(event: Event):
    event_id = len(events) + 1

    new_event = {
        "id": event_id,
        **event.dict()
    }

    events.append(new_event)

    return {
        "message": "Event created",
        "data": new_event
    }

@app.get("/events")
def get_events():
    return events

# ----------------------------
# Complaint APIs
# ----------------------------

@app.post("/complaints")
def create_complaint(complaint: Complaint):
    complaint_id = len(complaints) + 1

    new_complaint = {
        "id": complaint_id,
        "status": "Pending",
        **complaint.dict()
    }

    complaints.append(new_complaint)

    return {
        "message": "Complaint submitted",
        "data": new_complaint
    }

@app.get("/complaints")
def get_complaints():
    return complaints

@app.put("/complaints/{complaint_id}")
def update_complaint_status(
    complaint_id: int,
    status: str
):
    for complaint in complaints:
        if complaint["id"] == complaint_id:
            complaint["status"] = status
            return {
                "message": "Status updated",
                "data": complaint
            }

    raise HTTPException(
        status_code=404,
        detail="Complaint not found"
    )

# ----------------------------
# Group APIs
# ----------------------------

@app.post("/groups")
def create_group(group: Group):
    group_id = len(groups) + 1

    new_group = {
        "id": group_id,
        "members": [],
        **group.dict()
    }

    groups.append(new_group)

    return {
        "message": "Group created",
        "data": new_group
    }

@app.get("/groups")
def get_groups():
    return groups

# ----------------------------
# Dashboard API
# ----------------------------

@app.get("/dashboard")
def dashboard():
    return {
        "total_feeds": len(feeds),
        "total_events": len(events),
        "total_complaints": len(complaints),
        "total_groups": len(groups)
    }