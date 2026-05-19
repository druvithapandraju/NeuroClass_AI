from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ClassroomData(BaseModel):
    emotion: str
    attention: int

database = {}

@app.post("/update")
def update(data: ClassroomData):
    database["emotion"] = data.emotion
    database["attention"] = data.attention
    return {"status": "updated"}

@app.get("/")
def home():
    return {"message": "Server Running Successfully"}

@app.get("/analytics")
def analytics():
    return database