from fastapi import FastAPI,Path,HTTPException,Query
import json

app = FastAPI()

def load_data():
    with open("patients.json","r") as f:
        data = json.load(f)
    return data

@app.get('/')
def hello():
    return {"Aftab":"from NUML UNI"}

@app.get("/about")
def about():
    return {"Age":19,"DOB":"02-MAR-2026"}


@app.get("/view")
def view_data():
    data = load_data()
    for i in data.values():
        print(i)

    return data

@app.get("/patient/{p_id}")
def view_patient(p_id:str = Path(...,description="id of the patient in DB",example="P001")):
    data = load_data()

    if p_id in data:
        return data[p_id]
    # return {"error":"Data is not found"}
    raise HTTPException(status_code=404,detail="Patient not found!")


@app.get("/sort")
def sort_patients(sort_by:str = Query(...,description="sort on the basics of height,weight or bmi"), order:str = Query("asc",description="sort in desc and or asc order")) :
    view_fields = ["height","weight","bmi"]
    if sort_by not in view_fields:
        raise HTTPException(status_code=400,detail=f"Invalid field select from {view_fields}")
    if order not in ["asc","desc"]:
        raise HTTPException(status_code=400,detail="Invalid field select between asc and desc order")
    
    data = load_data()

    check = True if order == "desc" else False

    sort_data = sorted (data.values(),key=lambda x: x.get(sort_by,0),reverse=check)

    return sort_data