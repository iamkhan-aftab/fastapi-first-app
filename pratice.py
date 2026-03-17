from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return {"Name":"Muhammad Aftab Khan",
            "age":19}

@app.get("/edu")
def edu():
    return {"education":"intermediate"}
