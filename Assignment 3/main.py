import uvicorn
from fastapi import FastAPI, HTTPException, Response, Cookie, Depends
from passlib.context import CryptContext
from models import Base, User, Session, Student, Assignment
from sqlalchemy.orm import Session as DBSession
from database import SessionLocal, get_db
from typing import Annotated
from pydantic import BaseModel, EmailStr
from fastapi.responses import RedirectResponse
import uuid
from datetime import datetime, timedelta

# Password Hashing
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

def hash_password(password: str):
    if len(password) < 8:
        raise ValueError("Password must be at least 8 characters")
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)

# Pydantic Models
class RegisterModel(BaseModel):
    username: str
    password: str

class LoginModel(BaseModel):
    username: str
    password: str

class StudentModel(BaseModel):
    name: str
    email: EmailStr
    age: int
    gender: str
    course: str

class AssignmentModel(BaseModel):
    title: str
    desc: str

app = FastAPI()

@app.get("/")
def redirect_to_docs():
    return RedirectResponse(url="/docs")

# ================= AUTH =================

def get_current_user(
    session_id: Annotated[str | None, Cookie()] = None,
    db: DBSession = Depends(get_db)
):
    if session_id is None:
        raise HTTPException(status_code=401, detail="Please login first")

    session = db.query(Session).filter(
        Session.session_token == session_id
    ).first()

    if not session:
        raise HTTPException(status_code=401, detail="Invalid session")

    if datetime.utcnow() > session.expires_at:
        db.delete(session)
        db.commit()
        raise HTTPException(status_code=401, detail="Session expired")

    return session.user_id

def verify_admin(user_id: int, db: DBSession):
    user = db.query(User).filter(User.id == user_id).first()
    if not user or user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin role required")

# ================= REGISTER =================

@app.post("/register")
def register_user(data: RegisterModel, db: DBSession = Depends(get_db)):
    existing = db.query(User).filter(User.userName == data.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="Username already exists")

    hashed_pw = hash_password(data.password)
    new_user = User(
        userName=data.username,
        password=hashed_pw,
        role="user"
    )

    db.add(new_user)
    db.commit()
    return {"message": "User registered successfully"}

# ================= LOGIN =================

@app.post("/login")
def login_user(
    data: LoginModel,
    response: Response,
    db: DBSession = Depends(get_db)
):
    user = db.query(User).filter(User.userName == data.username).first()

    if not user or not verify_password(data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    token = str(uuid.uuid4())
    now = datetime.utcnow()
    expiry = now + timedelta(hours=1)

    new_session = Session(
        user_id=user.id,
        session_token=token,
        created_at=now,
        expires_at=expiry
    )

    db.add(new_session)
    db.commit()

    response.set_cookie(
        key="session_id",
        value=token,
        httponly=True,
        samesite="lax"
    )

    return {"message": "Login successful"}

# ================= LOGOUT =================

@app.post("/logout")
def logout_user(
    session_id: Annotated[str | None, Cookie()] = None,
    response: Response = None,
    db: DBSession = Depends(get_db)
):
    if session_id:
        session = db.query(Session).filter(
            Session.session_token == session_id
        ).first()
        if session:
            db.delete(session)
            db.commit()

    if response:
        response.delete_cookie("session_id")

    return {"message": "Logged out successfully"}

# ================= STUDENTS =================

@app.get("/students")
def get_students(
    user_id: int = Depends(get_current_user),
    db: DBSession = Depends(get_db)
):
    return db.query(Student).filter(
        Student.owner_id == user_id
    ).all()

@app.post("/students")
def create_student(
    data: StudentModel,
    user_id: int = Depends(get_current_user),
    db: DBSession = Depends(get_db)
):
    student = Student(
        name=data.name,
        email=data.email,
        age=data.age,
        gender=data.gender,
        course=data.course,
        owner_id=user_id
    )
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

@app.put("/students/{student_id}")
def update_student(
    student_id: int,
    data: StudentModel,
    user_id: int = Depends(get_current_user),
    db: DBSession = Depends(get_db)
):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    if student.owner_id != user_id:
        verify_admin(user_id, db)

    student.name = data.name
    student.email = data.email
    student.age = data.age
    student.gender = data.gender
    student.course = data.course

    db.commit()
    return {"message": "Student updated successfully"}

@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    user_id: int = Depends(get_current_user),
    db: DBSession = Depends(get_db)
):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    if student.owner_id != user_id:
        verify_admin(user_id, db)

    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully"}

# ================= ASSIGNMENTS =================

@app.get("/assignments")
def read_assignments(
    user_id: int = Depends(get_current_user),
    db: DBSession = Depends(get_db)
):
    return db.query(Assignment).filter(
        Assignment.owner_id == user_id
    ).all()

@app.post("/assignments")
def create_assignment(
    data: AssignmentModel,
    user_id: int = Depends(get_current_user),
    db: DBSession = Depends(get_db)
):
    assignment = Assignment(
        title=data.title,
        desc=data.desc,
        submitted_at=datetime.utcnow(),
        owner_id=user_id
    )
    db.add(assignment)
    db.commit()
    db.refresh(assignment)
    return assignment

@app.put("/assignments/{assignment_id}")
def update_assignment(
    assignment_id: int,
    data: AssignmentModel,
    user_id: int = Depends(get_current_user),
    db: DBSession = Depends(get_db)
):
    assignment = db.query(Assignment).filter(
        Assignment.id == assignment_id
    ).first()
    if not assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")

    if assignment.owner_id != user_id:
        verify_admin(user_id, db)

    assignment.title = data.title
    assignment.desc = data.desc
    db.commit()
    return {"message": "Assignment updated successfully"}

@app.delete("/assignments/{assignment_id}")
def delete_assignment(
    assignment_id: int,
    user_id: int = Depends(get_current_user),
    db: DBSession = Depends(get_db)
):
    assignment = db.query(Assignment).filter(
        Assignment.id == assignment_id
    ).first()
    if not assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")

    if assignment.owner_id != user_id:
        verify_admin(user_id, db)

    db.delete(assignment)
    db.commit()
    return {"message": "Assignment deleted successfully"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
