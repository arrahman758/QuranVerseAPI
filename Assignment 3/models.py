from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from passlib.context import CryptContext
from sqlalchemy import DateTime

Base = declarative_base()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    userName = Column(String, unique=True, index=True)
    password = Column(String)
    role = Column(String, default="user")

    sessions = relationship("Session", back_populates="user", cascade="all, delete-orphan")
    students = relationship("Student", back_populates="owner", cascade="all, delete-orphan")
    assignments = relationship("Assignment", back_populates="owner", cascade="all, delete-orphan")

    def verify_password(self, plain_password: str):
        return pwd_context.verify(plain_password, self.password)


class Session(Base):
    __tablename__ = "sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    session_token = Column(String, unique=True, index=True)
    created_at = Column(DateTime)
    expires_at = Column(DateTime)

    user = relationship("User", back_populates="sessions")


class Student(Base):
    __tablename__ = "student"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String)
    age = Column(Integer)
    gender = Column(String)
    course = Column(String)

    owner_id = Column(Integer, ForeignKey("users.id"), index=True)
    owner = relationship("User", back_populates="students")


class Assignment(Base):
    __tablename__ = "assignments"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    desc = Column(String)
    submitted_at = Column(String)

    owner_id = Column(Integer, ForeignKey("users.id"), index=True)
    owner = relationship("User", back_populates="assignments")
