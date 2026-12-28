from fastapi import FastAPI

app = FastAPI(title='HMS')

@app.get("/")
def base():
    return {"message:Welcome to HMS"}

@app.get("/viewdoctors")
def viewdoctors():
    return {"Doctor Availability for all departments"}

@app.get("/viewdoctor")
def viewdoctor():
    return {"Doctor Availability"}

@app.post("/bookappointment")
def bookappointment():
    return {"Booking Appointment"}

@app.post("/checkbookings")
def checkbookings():
    return {"Checking ur slot"}


@app.patch("/profile")
def profile():
    return {"profile"}


@app.get("/profile")
def profile():
    return {"profile"}

# /---------------------------------------------------/



@app.post("/createslot")
def createslot():
    return {"Crearing slots for patients"}

@app.put("/editslot")
def editslot():
    return {"Editing slots of patients"}

@app.delete("/deleteslot")
def deleteslot():
    return {"delete the patient slots"}

@app.get("/appointments")
def appointments():
    return {"psstient appointments"}

@app.put("/update")
def appointments():
    return {"psstient appointments"}






