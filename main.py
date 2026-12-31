from fastapi import FastAPI, Depends, HTTPException
from security import get_current_user, require_role, create_access_token
from database import get_db
import bcrypt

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
    return {"message":"Welcome to HMS"}

@app.post("/register")
def register(u:UserRegister):
    db = get_db()
    cursor = db.cursor()

    if u.role not in ['patient','doctor']:
        raise HTTPException(status_code=400,detail="Invalid role")

    if u.role == 'doctor' and not u.specialization:
        raise HTTPException(status_code=400,detail="Specialization is required")

    if u.Experiance_years is not None and u.Experiance_years < 0:
        raise HTTPException(status_code=400,detail="Experiance cannot be Negative")

    cursor.execute(
        "SELECT * FROM users where email = %s",
        (u.email,)
    )

    user = cursor.fetchone()

    if user:
        return {"message":"User already exists"}

    hashed_password = bcrypt.hashpw(
        u.password.encode('utf-8'),
        bcrypt.gensalt()
    ).decode('utf-8')

    cursor.execute(
        "INSERT INTO users(name,email,hashed_password,role) values (%s,%s,%s,%s)",
        (u.name,u.email,hashed_password,u.role)
    )

    user_id = cursor.lastrowid

    if u.role == 'doctor':
        cursor.execute(
            "INSERT INTO doctors(user_id,specialization,experiance_years) values(%s,%s,%s)",
            (user_id,u.specialization,u.Experiance_years)
        )

    db.commit()

    return {"message":f"Welcome,{u.name}. Registration Successfully",
            "user_id":user_id,
            "role":u.role}


@app.post("/login")
def login(u:UserLogin):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM users WHERE email=%s",
        (u.email,)
    )

    user = cursor.fetchone()

    if not user:
        raise HTTPException(status_code=404,detail="Email is not present")

    if not user['is_active']:
        raise HTTPException(status_code=403,detail="The user is inactive")

    if bcrypt.checkpw(
        u.password.encode('utf-8'),
        user['hashed_password'].encode('utf-8')
    ):
        access_token = create_access_token({
            "sub":str(user["id"]),
            "role":user["role"]
        })

        return {
            "message":"Login Successful",
            "access_token":access_token,
            "token_type":"bearer",
            "user_id":user['id'],
            "name":user['name'],
            "role":user['role']
        }

    raise HTTPException(status_code=401,detail='Invalid password')


@app.get("/profile")
def profile(current_user:dict = Depends(get_current_user)):
    return {"message":"Current user profile","user":current_user}


#patient routes

@app.get("/patient/doctors")
def view_doctors(current_user:dict = Depends(require_role("patient"))):
    return {"message":"Doctors retrieved successfully","user":current_user}


@app.get("/patient/slots/{doctor_id}")
def view_slots(doctor_id:int, current_user:dict = Depends(require_role("patient"))):
    return {"message":"Available slots retrieved Successfully"}


@app.post("/patient/book-appointment")
def book_appointment(appointment:AppointmentCreate, Current_user:dict = Depends(require_role("patient"))):
    return {'message':"Appointment Booked Successfully"}


@app.patch("/patient/cancel-appointment/{appointment_id}")
def cancel_appointment(appointment_id:int, Current_user:dict = Depends(require_role("patient"))):
    return {'message':"Appointment Cancelled Successfully"}


@app.get("/patient/appointments")
def my_appointments(Current_user:dict = Depends(require_role("patient"))):
    return {'message':"Patient Appointments retrieved Successfully"}


@app.get("/patient/profile")
def patient_profile(Current_user:dict = Depends(require_role("patient"))):
    return {'message':"Patient profile retrieved Successfully"}


#Doctor Routes

@app.get("/doctor/slots")
def my_slots(Current_user:dict = Depends(require_role("doctor"))):
    return {'message':"Doctor slots retrieved Successfully"}


@app.post("/doctor/slots")
def create_slot(slot:SlotCreate,Current_user:dict = Depends(require_role("doctor"))):
    return {'message':"Slots created Successfully"}


@app.put("/doctor/slots/{slot_id}")
def update_slot(slot_id:int,slot:SlotUpdate,Current_user:dict = Depends(require_role("doctor"))):
    return {'message':"Slots updated Successfully"}


@app.delete("/doctor/slots/{slot_id}")
def delete_slot(slot_id:int,Current_user:dict = Depends(require_role("doctor"))):
    return {'message':"Slots deleted Successfully"}


@app.get("/doctor/appointments")
def doctor_appointments(Current_user:dict = Depends(require_role("doctor"))):
    return {'message':"Doctor appointments retrieved Successfully"}


@app.patch("/doctor/appointments/{appointment_id}")
def update_appointments(appointment_id:int,data:AppointmentStatusUpdate,Current_user:dict = Depends(require_role("doctor"))):
    return {'message':"Appointment status updated Successfully"}


@app.get("/doctor/profile")
def doctor_profile(Current_user:dict = Depends(require_role("doctor"))):
    return {'message':"Doctor profile retrieved Successfully"}


#admin

@app.get("/admin/doctors")
def all_doctors(Current_user:dict = Depends(require_role("admin"))):
    return {'message':"All doctors retrieved Successfully"}


@app.patch("/admin/doctors/{doctor_id}/reject")
def reject_doctor(doctor_id:int,Current_user:dict = Depends(require_role("admin"))):
    return {'message':"Doctor rejected Successfully"}


@app.patch("/admin/doctors/{doctor_id}/approve")
def approve_doctor(doctor_id:int,Current_user:dict = Depends(require_role("admin"))):
    return {'message':"Doctor approved Successfully"}


@app.put("/admin/doctors/{doctor_id}")
def edit_doctor(doctor_id:int,docotor:DoctorUpdate,Current_user:dict = Depends(require_role("admin"))):
    return {'message':"Doctor updated Successfully"}


@app.get("/admin/patients")
def all_patient(Current_user:dict = Depends(require_role("admin"))):
    return {'message':"All patients retrieved Successfully"}


@app.put("/admin/patients/{patient_id}")
def edit_patient(patient_id:int,patient:patientUpdate,Current_user:dict = Depends(require_role("admin"))):
    return {'message':"Patient updated Successfully"}