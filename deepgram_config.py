from config import load_prompt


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
    }
]

def process_booking(appointment_details):
    return "done"

def get_test_preparation_guidelines(test_name):
    return "done"
def get_optimal_test_timing(current_date, current_time):
    return "done"
def get_appointment_summary(appointment_id):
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


FUNCTION_MAP = {
    "book_appointment": book_appointment,
    "suggest_preparation_guidelines": suggest_preparation_guidelines,
    "recommend_optimal_timing": recommend_optimal_timing,
    "confirm_booking": confirm_booking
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
                "listen": {"model": "nova-2"},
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