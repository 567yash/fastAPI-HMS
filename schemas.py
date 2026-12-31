from pydantic import BaseModel,EmailStr
from datetime import date,time
from typing import Optional,Literal

#auth models
class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: Literal["patient", "doctor"]
    specialization: Optional[str] = None
    Experiance_years: Optional[int] = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str

#Doctor models
class DoctorResponse(BaseModel):
    id : int
    name :str
    email:EmailStr
    specialization:str
    experience_years:int

class DoctorUpdate(BaseModel):
    name:Optional[str] = None
    specialization: Optional[str] = None
    experience_years:Optional[int] = None

#slot Models
class SlotCreate(BaseModel):
    slot_date:date
    slot_time:time
class SlotUpdate(BaseModel):
    slot_date: Optional[date] = None
    slot_time: Optional[time] = None

#Appointment models 
class AppointmentCreate(BaseModel):
    slot_id : int

class AppointmentStatusUpdate(BaseModel):
    status: Literal["CONFIRMED","CANCELLED"]

#Patient Models 
class patientUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None


