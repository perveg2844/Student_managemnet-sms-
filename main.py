from fastapi import FastAPI
from database import engine,Base
from database import engine
from model.student_model import Student
from controller.student_controller import router

app=FastAPI()
Base.metadata.create_all(engine)

app.include_router(router)