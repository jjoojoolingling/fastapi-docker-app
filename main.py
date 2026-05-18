from fastapi import FastAPI

app = FastAPI()

courses = [
    {"id": 1, "name": "Python"},
    {"id": 2, "name": "FastAPI"}
]


@app.get("/")
def home():
    return {"message": "FastAPI Docker Assignment"}


@app.get("/courses")
def get_courses():
    return courses
