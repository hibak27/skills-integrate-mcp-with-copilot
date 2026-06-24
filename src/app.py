"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os
from pathlib import Path

app = FastAPI(title="Mergington High School API",
              description="API for viewing and signing up for extracurricular activities")

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# In-memory activity database
activities = {
    "Chess Club": {
        "description": "Learn strategies and compete in chess tournaments",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 12,
        "capacity": 12,
        "price": 0,
        "location": "Room 101",
        "manager": "Coach Lewis",
        "audience": "All students",
        "status": "Open",
        "registration_open": True,
        "external_registration_url": None,
        "created_at": "2026-05-28",
        "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
    },
    "Programming Class": {
        "description": "Learn programming fundamentals and build software projects",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "capacity": 20,
        "price": 0,
        "location": "Computer Lab",
        "manager": "Ms. Rivera",
        "audience": "Grades 9-12",
        "status": "Open",
        "registration_open": True,
        "external_registration_url": "https://registration.mergington.edu/programming-class",
        "created_at": "2026-06-01",
        "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
    },
    "Gym Class": {
        "description": "Physical education and sports activities",
        "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
        "max_participants": 30,
        "capacity": 30,
        "price": 0,
        "location": "Gymnasium",
        "manager": "Coach Adams",
        "audience": "All students",
        "status": "Open",
        "registration_open": True,
        "external_registration_url": None,
        "created_at": "2026-05-20",
        "participants": ["john@mergington.edu", "olivia@mergington.edu"]
    },
    "Soccer Team": {
        "description": "Join the school soccer team and compete in matches",
        "schedule": "Tuesdays and Thursdays, 4:00 PM - 5:30 PM",
        "max_participants": 22,
        "capacity": 22,
        "price": 0,
        "location": "Soccer Field",
        "manager": "Coach Patel",
        "audience": "Grades 10-12",
        "status": "Open",
        "registration_open": True,
        "external_registration_url": None,
        "created_at": "2026-05-22",
        "participants": ["liam@mergington.edu", "noah@mergington.edu"]
    },
    "Basketball Team": {
        "description": "Practice and play basketball with the school team",
        "schedule": "Wednesdays and Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 15,
        "capacity": 15,
        "price": 0,
        "location": "Gymnasium",
        "manager": "Coach Bennett",
        "audience": "Grades 9-12",
        "status": "Open",
        "registration_open": True,
        "external_registration_url": None,
        "created_at": "2026-05-26",
        "participants": ["ava@mergington.edu", "mia@mergington.edu"]
    },
    "Art Club": {
        "description": "Explore your creativity through painting and drawing",
        "schedule": "Thursdays, 3:30 PM - 5:00 PM",
        "max_participants": 15,
        "capacity": 15,
        "price": 5,
        "location": "Art Studio",
        "manager": "Ms. Chen",
        "audience": "All students",
        "status": "Open",
        "registration_open": True,
        "external_registration_url": None,
        "created_at": "2026-05-30",
        "participants": ["amelia@mergington.edu", "harper@mergington.edu"]
    },
    "Drama Club": {
        "description": "Act, direct, and produce plays and performances",
        "schedule": "Mondays and Wednesdays, 4:00 PM - 5:30 PM",
        "max_participants": 20,
        "capacity": 20,
        "price": 0,
        "location": "Auditorium",
        "manager": "Mr. Bennett",
        "audience": "All students",
        "status": "External Registration",
        "registration_open": False,
        "external_registration_url": "https://events.mergington.edu/drama-club",
        "created_at": "2026-06-02",
        "participants": ["ella@mergington.edu", "scarlett@mergington.edu"]
    },
    "Math Club": {
        "description": "Solve challenging problems and participate in math competitions",
        "schedule": "Tuesdays, 3:30 PM - 4:30 PM",
        "max_participants": 10,
        "capacity": 10,
        "price": 0,
        "location": "Room 204",
        "manager": "Mr. Thompson",
        "audience": "Grades 9-12",
        "status": "Open",
        "registration_open": True,
        "external_registration_url": None,
        "created_at": "2026-05-29",
        "participants": ["james@mergington.edu", "benjamin@mergington.edu"]
    },
    "Debate Team": {
        "description": "Develop public speaking and argumentation skills",
        "schedule": "Fridays, 4:00 PM - 5:30 PM",
        "max_participants": 12,
        "capacity": 12,
        "price": 0,
        "location": "Room 110",
        "manager": "Ms. Alvarez",
        "audience": "Grades 10-12",
        "status": "Open",
        "registration_open": True,
        "external_registration_url": None,
        "created_at": "2026-05-25",
        "participants": ["charlotte@mergington.edu", "henry@mergington.edu"]
    }
}


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    return activities


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):
    """Sign up a student for an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    # Get the specific activity
    activity = activities[activity_name]

    # Validate student is not already signed up
    if email in activity["participants"]:
        raise HTTPException(
            status_code=400,
            detail="Student is already signed up"
        )

    # Validate registration state and capacity
    if not activity.get("registration_open", True):
        raise HTTPException(
            status_code=400,
            detail="Registration for this activity is closed"
        )

    capacity = activity.get("capacity", activity.get("max_participants", 0))
    if len(activity["participants"]) >= capacity:
        raise HTTPException(
            status_code=400,
            detail="Activity is full"
        )

    # Add student
    activity["participants"].append(email)
    return {"message": f"Signed up {email} for {activity_name}"}


@app.delete("/activities/{activity_name}/unregister")
def unregister_from_activity(activity_name: str, email: str):
    """Unregister a student from an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    # Get the specific activity
    activity = activities[activity_name]

    # Validate student is signed up
    if email not in activity["participants"]:
        raise HTTPException(
            status_code=400,
            detail="Student is not signed up for this activity"
        )

    # Remove student
    activity["participants"].remove(email)
    return {"message": f"Unregistered {email} from {activity_name}"}
