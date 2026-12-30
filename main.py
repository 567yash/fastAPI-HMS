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

#Doctor Routes


@app.get("/doctor/slots")
def my_slots(Current_user: dict = Depends(require_role("doctor"))):
    return{'message':"doctor  slots reteieved  Succesfully"}

@app.post("/doctor/slots")
def create_slot(slot:SlotCreate,Current_user: dict = Depends(require_role("doctor"))):
    return{'message':"slots created  Succesfully"}

@app.put("/doctor/slots/{slot_id}")
def create_slot(slot_id:int,slot:SlotUpdate,Current_user: dict = Depends(require_role("doctor"))):
    return{'message':"slots updated  Succesfully"}

@app.delete("/doctor/slots/{slot_id}")
def delete_slot(slot_id:int,Current_user: dict = Depends(require_role("doctor"))):
    return{'message':"slots deleted  Succesfully"}

@app.get("/doctor/appontments}")
def doctor_appointments(Current_user: dict = Depends(require_role("doctor"))):
    return{'message':"doctor appontments retrieved Succesfully"}

@app.patch("/doctor/appontments/{appointment_id}}")
def update_appointments(appointment_id:int,data:AppointmentStatusUpdate,Current_user: dict = Depends(require_role("doctor"))):
    return{'message':" appontment status updated Succesfully"}

@app.get("/doctor/profile}")
def doctor_profile(Current_user: dict = Depends(require_role("doctor"))):
    return{'message':"doctor profile retrieved Succesfully"}


#admin

@app.get("/admin/doctors}")
def all_doctors(Current_user: dict = Depends(require_role("admin"))):
    return{'message':"all doctors retrieved Succesfully"}

@app.patch("/admin/doctors/{doctor_id}/reject}")
def reject_doctor(doctor_id:int,Current_user: dict = Depends(require_role("admin"))):
    return{'message':" doctor rejected Succesfully"}

@app.patch("/admin/doctors/{doctor_id}/approve}")
def approve_doctor(doctor_id:int,Current_user: dict = Depends(require_role("admin"))):
    return{'message':" doctor approved Succesfully"}

@app.put("/admin/doctors/{doctor_id}}")
def edit_doctor(doctor_id:int,docotor:DoctorUpdate,Current_user: dict = Depends(require_role("admin"))):
    return{'message':" doctor updated Succesfully"}

@app.get("/admin/patients")
def all_patient(Current_user: dict = Depends(require_role("admin"))):
    return{'message':" doctor updated Succesfully"}

@app.put("/admin/patients/{patient_id}")
def  edit_patient(patient_id:int,patient:patientUpdate,Current_user: dict = Depends(require_role("admin"))):
    return{'message':" doctor updated Succesfully"}

# @app.put("/admin/patients/{patient_id}")
# def  edit_patient(Current_user: dict = Depends(require_role("admin"))):
#     return{'message':" doctor updated Succesfully"}