from datetime import datetime, timezone
from typing import Optional
from fastapi import FastAPI, HTTPException
from sqlmodel import SQLModel, Field, Session, create_engine, select

engine = create_engine("sqlite:///./smart_school_server.db", connect_args={"check_same_thread": False})

class Student(SQLModel, table=True):
    id: str = Field(primary_key=True)
    name_bn: str
    name_en: Optional[str] = None
    roll: str
    class_name: str
    section: str
    guardian_phone: Optional[str] = None
    address: Optional[str] = None
    updated_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

class StudentSync(SQLModel):
    id: str
    name_bn: str
    name_en: Optional[str] = None
    roll: str
    class_name: str
    section: str
    guardian_phone: Optional[str] = None
    address: Optional[str] = None

app = FastAPI(title="Smart School Management API", version="0.1.0")

@app.on_event("startup")
def startup():
    SQLModel.metadata.create_all(engine)

@app.get("/health")
def health():
    return {"status": "ok", "service": "smart-school-api"}

@app.post("/api/v1/students/sync")
def sync_student(payload: StudentSync):
    with Session(engine) as session:
        existing = session.get(Student, payload.id)
        values = payload.model_dump()
        values["updated_at"] = datetime.now(timezone.utc).isoformat()
        if existing:
            for key, value in values.items():
                setattr(existing, key, value)
            session.add(existing)
        else:
            session.add(Student(**values))
        session.commit()
    return {"ok": True, "id": payload.id, "message": "Student synced"}

@app.get("/api/v1/students")
def list_students(class_name: Optional[str] = None):
    with Session(engine) as session:
        query = select(Student)
        if class_name:
            query = query.where(Student.class_name == class_name)
        return session.exec(query).all()
