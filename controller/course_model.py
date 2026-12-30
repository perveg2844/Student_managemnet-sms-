from fastapi import FastAPI
from database import Base, engine
from model.student_model import Student

app = FastAPI()

Base.metadata.create_all(engine)


@app.get("/")
def home():
    return {
        "message": "Welcome to Student API"
    }

@app.get("/students")
def get_students():
    return {
        "message": "All students"
    }
