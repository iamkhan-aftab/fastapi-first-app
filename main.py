from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def hello():
    return {"Aftab":"from NUML UNI"}

@app.get("/about")
def about():
    return {"Age":19,"DOB":"02-MAR-2026"}