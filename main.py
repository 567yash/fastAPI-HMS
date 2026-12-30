from fastapi import FastAPI,Depends
from security import get_current_user,require_role

from schemas import(
    DoctorResponse,
    UserRegister,
    UserLogin,
    DoctorUpdate,
    SlotCreate,
    SlotUpdate,
    AppointmentCreate,
    AppointmentStatusUpdate,
    patientUpdate
)

app = FastAPI(title='HMS')

@app.get("/")
def base():
    return {"message:Welcome to HMS"}

@app.post("/register")
def register(user:UserRegister):
    return {"message":"User Registered Successfully"}

@app.get("/login")
def login(user:UserLogin):
    return {"message":"Login Successfully"}


@app.get("/profile")
def profile(current_user:dict = Depends (get_current_user)):
    return {"message":"Current user profile","user":current_user}


#patient routes
@app.get("/patient/doctors")
def view_doctors(current_user:dict = Depends(require_role("patient"))):
    return {"message":"Doctors retrieved succsfully","user":current_user}


@app.get("/patient/doctors")
def view_doctors(current_user:dict = Depends(require_role("patient"))):
    return {"message":"Doctors retrieved succsfully","user":current_user}

@app.get("/patient/slots/{doctor_id}")
def view_slots(doctor_id:int, current_user:dict = Depends(require_role("patient"))):
    return {"message":"Available slots retrieved Succesfully"}

@app.post("/patient/book-appointment")
def book_appointment(appointment:AppointmentCreate, Current_user: dict = Depends(require_role("patient"))):
    return{'message':"Appointment Booked Succesfully"}

@app.patch("/patient/cancel-appointment/{appointment_id}")
def cancel_appointment(appointment_id:int, Current_user: dict = Depends(require_role("patient"))):
    return{'message':"Appointment Cancelled Succesfully"}

@app.get("/patient/appointments")
def my_appointments(Current_user: dict = Depends(require_role("patient"))):
    return{'message':"patient Appointment reteieved  Succesfully"}

@app.get("/patient/profile")
def patient_profile(Current_user: dict = Depends(require_role("patient"))):
    return{'message':"patient profile reteieved  Succesfully"}



