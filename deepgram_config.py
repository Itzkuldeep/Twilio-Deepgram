from config import load_prompt
import pymysql
import json

def execute_query(query):
    try:
        connection = pymysql.connect(
            host="localhost",
            user="root",
            password="",
            database="doctors_details"
        )
        with connection.cursor() as cursor:
            cursor.execute(query)
            connection.commit()
            if "select" in query.lower():
                return cursor.fetchall()
            else:
                print("Query executed successfully")
                return True
    except Exception as e:
        print(f"Error: {e}")
        
    finally:
        connection.close()
        
        
  
FUNCTION_DEFINITIONS = [
    {
        "name": "book_appointment",
        "description": "Book a healthcare diagnostic test appointment.",
        "parameters": {
            "type": "object",
            "properties": {
                "patient_name": {"type": "string", "description": "Full name of the patient."},
                "reason": {"type": "string", "description": "Reason for the appointment."},
                "doctor_name": {"type": "string", "description": "Name of the preferred doctor."},
                "preferred_date": {"type": "string", "description": "Preferred appointment date in YYYY-MM-DD format."},
                "preferred_time": {"type": "string", "description": "Preferred appointment time in HH:MM format."},
                "city": {"type": "string", "description": "City where the appointment should be booked."},
                "phone": {"type": "string", "description": "Valid phone number of the patient."}
            },
            "required": ["patient_name", "reason", "doctor_name", "preferred_date", "preferred_time", "city", "phone"]
        }
    },
    {
        "name": "suggest_preparation_guidelines",
        "description": "Provide preparation guidelines for a selected test.",
        "parameters": {
            "type": "object",
            "properties": {
                "test_name": {"type": "string", "description": "Name of the test for which preparation guidelines are needed."}
            },
            "required": ["test_name"]
        }
    },
    {
        "name": "recommend_optimal_timing",
        "description": "Suggest the best time to schedule a test based on current date and time.",
        "parameters": {
            "type": "object",
            "properties": {
                "current_date": {"type": "string", "description": "Current date in YYYY-MM-DD format."},
                "current_time": {"type": "string", "description": "Current time in HH:MM format."}
            },
            "required": ["current_date", "current_time"]
        }
    },
    {
        "name": "confirm_booking",
        "description": "Confirm a booked appointment and summarize the details.",
        "parameters": {
            "type": "object",
            "properties": {
                "appointment_id": {"type": "string", "description": "Unique ID of the booked appointment."}
            },
            "required": ["appointment_id"]
        }
    },
    {
        "name": "cancel_bookings",
        "description": "Cancel a booked appointment based on the patient's name and phone number.",
        "parameters": {
            "type": "object",
            "properties": {
                "patient_name": {"type": "string", "description": "Full name of the patient."},
                "phone": {"type": "string", "description": "Valid phone number of the patient."}
            },
            "required": ["patient_name", "phone"]
        }
    },
    {
        "name": "reschedule_appointment",
        "description": "Reschedule an existing appointment based on the new date and time.",
        "parameters": {
            "type": "object",
            "properties": {
                "patient_name": {"type": "string", "description": "Full name of the patient."},
                "phone": {"type": "string", "description": "Valid phone number of the patient."},
                "new_date": {"type": "string", "description": "New appointment date in YYYY-MM-DD format."},
                "new_time": {"type": "string", "description": "New appointment time in HH:MM format."}
            },
            "required": ["patient_name", "phone", "new_date", "new_time"]
        }
    }
]


async def process_booking(appointment_details):
    query = "INSERT INTO appointments (patient_name, reason, doctor_name, preferred_date, preferred_time, city, phone) VALUES ('%s', '%s', '%s', '%s','%s','%s', '%s')"
    # Extract values from appointment_details dictionary
    values = (
      appointment_details.get("patient_name"),
        appointment_details.get("reason"),
        appointment_details.get("doctor_name"),
        appointment_details.get("preferred_date"),
        appointment_details.get("preferred_time"),
        appointment_details.get("city"),
        appointment_details.get("phone")
    )
    final_query = query % values
    execute_query(final_query)
    # return "done"
    return "Appointment booked successfully."
    
async def reschedule_appointment(patient_name, phone, new_date, new_time):
    """Reschedule an existing appointment based on the new date and time."""
    checking = "SELECT * FROM appointments WHERE patient_name='%s' AND phone='%s'"
    final_checking = checking % (patient_name, phone)
    if execute_query(final_checking):
        query = "UPDATE appointments SET preferred_date='%s', preferred_time='%s' WHERE patient_name='%s' AND phone='%s'"
        final_query = query % (new_date, new_time, patient_name, phone)
        execute_query(final_query)
        return "Appointment rescheduled successfully."
    else:
        return "No appointment found for the provided details"

async def cancel_appointment(patient_name, phone):
    checking = "SELECT * FROM appointments WHERE patient_name='%s' AND phone='%s'"
    final_checking = checking % (patient_name, phone)
    if execute_query(final_checking):
        query = "DELETE FROM appointments WHERE patient_name='%s' AND phone='%s'"
        final_query = query % (patient_name, phone)
        execute_query(final_query)
        return "Appointment cancelled successfully."
    else:
        return "No appointment found for the provided details"
    # return "done"

async def get_test_preparation_guidelines(test_name):
    # return "done"
    pass
async def get_optimal_test_timing(current_date, current_time):
    return "done"
async def get_appointment_summary(appointment_id):
    return "done"
async def book_appointment(params):
    """Book a new appointment based on patient details."""
    appointment_details = {
        "patient_name": params.get("patient_name"),
        "reason": params.get("reason"),
        "doctor_name": params.get("doctor_name"),
        "preferred_date": params.get("preferred_date"),
        "preferred_time": params.get("preferred_time"),
        "city": params.get("city"),
        "phone": params.get("phone")
    }
    result = await process_booking(appointment_details)
    return result

async def suggest_preparation_guidelines(params):
    """Provide test preparation instructions."""
    test_name = params.get("test_name")
    result = await get_test_preparation_guidelines(test_name)
    return result

async def recommend_optimal_timing(params):
    """Suggest the best time for a diagnostic test."""
    current_date = params.get("current_date")
    current_time = params.get("current_time")
    result = await get_optimal_test_timing(current_date, current_time)
    return result

async def confirm_booking(params):
    """Confirm the appointment and provide a summary."""
    appointment_id = params.get("appointment_id")
    result = await get_appointment_summary(appointment_id)
    return result

async def cancel_bookings(params):
    """Cancel a booked appointment based on the name and number."""
    patient_name = params.get("patient_name")
    phone = params.get("phone")
    result = await cancel_appointment(patient_name, phone)
    return result

async def reschedule_appointment(params):
    """Reschedule an existing appointment based on the new time."""
    patient_name = params.get("patient_name")
    phone = params.get("phone")
    new_date = params.get("new_date")
    new_time = params.get("new_time")
    result = await reschedule_appointment(patient_name, phone, new_date, new_time)
    return result

FUNCTION_MAP = {
    "book_appointment": book_appointment,
    "suggest_preparation_guidelines": suggest_preparation_guidelines,
    "recommend_optimal_timing": recommend_optimal_timing,
    "confirm_booking": confirm_booking,
    "cancel_bookings": cancel_bookings,
    "reschedule_appointment": reschedule_appointment
}

config_message = {
    "type": "SettingsConfiguration","audio": {
                "input": {
                    "encoding": "mulaw",
                    "sample_rate": 8000,
                },
                "output": {
                    "encoding": "mulaw",
                    "sample_rate": 8000,
                    "container": "none",
                },
            },
    "agent": {
                "listen": {"model": "nova-2", 

                           },
                "think": {
                    "provider": {
                        "type": "open_ai",
                    },
                    "model": "gpt-4o-mini",
                    "instructions": load_prompt("test"),
                    "functions": FUNCTION_DEFINITIONS,
                },
                "speak": {"model": "aura-asteria-en"},
            },
}