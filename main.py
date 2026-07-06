import os
import json
from typing import List, Dict, Set, Tuple, Any
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

app = FastAPI(title="Intern Management System API")

# ----------------------------------------------------
# Core Data Structures & Database
# ----------------------------------------------------
# Nested Dictionary: student_db = { student_id_tuple: student_profile_dict }
# student_id_tuple: (department_code: str, roll_number: int)
# student_profile_dict: { name, cgpa, role, skills (set), projects (list), student_id (tuple) }
student_db: Dict[Tuple[str, int], Dict[str, Any]] = {}


# Pydantic models for incoming API requests
class StudentCreateRequest(BaseModel):
    department: str = Field(..., min_length=1, description="Department code, e.g., CS")
    roll_number: int = Field(..., gt=0, description="Roll number, e.g., 101")
    name: str = Field(..., min_length=1, description="Student name")
    cgpa: float = Field(..., ge=0.0, le=10.0, description="Cumulative Grade Point Average (0-10)")
    role: str = Field(..., min_length=1, description="Interested role, e.g., Developer")
    projects: List[str] = Field(default_factory=list, description="List of project names")
    skills: List[str] = Field(default_factory=list, description="List of skills (duplicates allowed in input)")


# ----------------------------------------------------
# Helper Functions implementing logic
# ----------------------------------------------------

def add_student_to_db(
    dept: str, 
    roll: int, 
    name: str, 
    cgpa: float, 
    role: str, 
    projects: List[str], 
    skills: List[str]
) -> Dict[str, Any]:
    """
    Core function to clean inputs and store the student profile.
    Uses:
      - Tuple for Student ID
      - Set for unique skills (automatically removes duplicates)
      - List for projects
      - Dictionary for student profile
      - Nested Dictionary for student database
    """
    # Create fixed Student ID (Tuple)
    student_id: Tuple[str, int] = (dept.strip().upper(), roll)
    
    # Store skills in a Set to automatically remove duplicates (Requirement 4 & 5)
    # Strip whitespace and capitalize for consistency
    cleaned_skills: Set[str] = {skill.strip() for skill in skills if skill.strip()}
    
    # Clean projects list
    cleaned_projects: List[str] = [proj.strip() for proj in projects if proj.strip()]
    
    # Create Student Profile (Dictionary)
    profile: Dict[str, Any] = {
        "student_id": student_id,  # Tuple
        "name": name.strip(),
        "cgpa": round(cgpa, 2),
        "role": role.strip(),
        "projects": cleaned_projects,  # List
        "skills": cleaned_skills,  # Set
    }
    
    # Store in database (Nested Dictionary)
    student_db[student_id] = profile
    return profile


def check_eligibility(profile: Dict[str, Any]) -> bool:
    """
    Check eligibility based on conditions (Requirement 7):
      - CGPA >= 7
      - Must have "Python" skill (case-insensitive check)
    """
    # Get CGPA (float)
    cgpa = profile.get("cgpa", 0.0)
    
    # Get Skills (set)
    skills = profile.get("skills", set())
    
    # Check conditions
    has_high_cgpa = cgpa >= 7.0
    has_python = any(s.lower() == "python" for s in skills)
    
    return has_high_cgpa and has_python


def get_students_as_list() -> List[Dict[str, Any]]:
    """
    Returns a List of dictionaries of all student profiles.
    Used for general iterations and API output formatting.
    """
    student_list = []
    # Loops to iterate through the nested dictionary
    for student_id, profile in student_db.items():
        # Clone to avoid mutating database values, converting Tuple and Set to JSON serializable formats
        serializable_profile = {
            "student_id": {
                "department": student_id[0],
                "roll_number": student_id[1],
                "formatted": f"{student_id[0]}-{student_id[1]}"
            },
            "name": profile["name"],
            "cgpa": profile["cgpa"],
            "role": profile["role"],
            "projects": profile["projects"],
            "skills": sorted(list(profile["skills"])), # Set converted to sorted list
            "eligible": check_eligibility(profile)
        }
        student_list.append(serializable_profile)
    return student_list


# ----------------------------------------------------
# Challenge Implementations
# ----------------------------------------------------

def get_topper_student() -> Dict[str, Any] | None:
    """
    Challenge 2: Find the topper (highest CGPA).
    Uses loops and comparison.
    """
    if not student_db:
        return None
        
    topper_profile = None
    max_cgpa = -1.0
    
    for profile in student_db.values():
        if profile["cgpa"] > max_cgpa:
            max_cgpa = profile["cgpa"]
            topper_profile = profile
            
    if topper_profile:
        # Return serialized format
        student_id = topper_profile["student_id"]
        return {
            "student_id": f"{student_id[0]}-{student_id[1]}",
            "name": topper_profile["name"],
            "cgpa": topper_profile["cgpa"],
            "role": topper_profile["role"],
            "projects": topper_profile["projects"],
            "skills": sorted(list(topper_profile["skills"])),
            "eligible": check_eligibility(topper_profile)
        }
    return None


def get_all_unique_skills_set() -> Set[str]:
    """
    Challenge 3: Display all unique skills across students.
    Uses Set union operations.
    """
    all_skills: Set[str] = set()
    for profile in student_db.values():
        # Union the sets
        all_skills = all_skills.union(profile["skills"])
    return all_skills


def search_by_name(query_name: str) -> List[Dict[str, Any]]:
    """
    Challenge 4: Search student by name.
    Matches substrings case-insensitively.
    """
    query = query_name.strip().lower()
    matches = []
    
    for s_id, profile in student_db.items():
        if query in profile["name"].lower():
            # Create serialized representation
            matches.append({
                "student_id": {
                    "department": s_id[0],
                    "roll_number": s_id[1],
                    "formatted": f"{s_id[0]}-{s_id[1]}"
                },
                "name": profile["name"],
                "cgpa": profile["cgpa"],
                "role": profile["role"],
                "projects": profile["projects"],
                "skills": sorted(list(profile["skills"])),
                "eligible": check_eligibility(profile)
            })
    return matches


def export_database_to_json_structure() -> Dict[str, Any]:
    """
    Challenge 5: Convert data into JSON-like structure.
    Converts tuple keys to string representation and sets to lists.
    """
    json_db = {}
    for student_id, profile in student_db.items():
        # Tuple key converted to string key
        key_str = f"{student_id[0]}-{student_id[1]}"
        json_db[key_str] = {
            # Student ID tuple converted to a list
            "student_id_tuple": list(student_id),
            "name": profile["name"],
            "cgpa": profile["cgpa"],
            "role": profile["role"],
            "projects": profile["projects"],
            # Set converted to list
            "skills_list": list(profile["skills"]),
            "eligible": check_eligibility(profile)
        }
    return json_db


# ----------------------------------------------------
# FastAPI Routing
# ----------------------------------------------------

@app.get("/", response_class=HTMLResponse)
def get_index_page():
    """Serves the single page application HTML."""
    template_path = os.path.join(os.path.dirname(__file__), "templates", "index.html")
    if not os.path.exists(template_path):
        raise HTTPException(status_code=404, detail="Frontend template index.html not found.")
    with open(template_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    return HTMLResponse(content=html_content)


@app.get("/api/students")
def api_get_students():
    """Get list of all students."""
    return get_students_as_list()


@app.post("/api/students", status_code=201)
def api_add_student(req: StudentCreateRequest):
    """Add a student to the database."""
    student_id = (req.department.strip().upper(), req.roll_number)
    if student_id in student_db:
        raise HTTPException(
            status_code=400, 
            detail=f"Student with ID {req.department.upper()}-{req.roll_number} already exists."
        )
    profile = add_student_to_db(
        dept=req.department,
        roll=req.roll_number,
        name=req.name,
        cgpa=req.cgpa,
        role=req.role,
        projects=req.projects,
        skills=req.skills
    )
    # Return serializable format
    return {
        "student_id": f"{student_id[0]}-{student_id[1]}",
        "name": profile["name"],
        "cgpa": profile["cgpa"],
        "role": profile["role"],
        "projects": profile["projects"],
        "skills": sorted(list(profile["skills"])),
        "eligible": check_eligibility(profile)
    }


@app.get("/api/challenges/topper")
def api_get_topper():
    """Challenge 2: Get topper."""
    topper = get_topper_student()
    if not topper:
        return {"message": "No students found in the database."}
    return topper


@app.get("/api/challenges/skills")
def api_get_unique_skills():
    """Challenge 3: Get unique skills across all students."""
    return sorted(list(all_skills_set := get_all_unique_skills_set()))


@app.get("/api/challenges/search")
def api_search_students(name: str = Query(..., description="Query name to search")):
    """Challenge 4: Search student by name."""
    return search_by_name(name)


@app.get("/api/challenges/json")
def api_export_json():
    """Challenge 5: Export JSON representation."""
    return export_database_to_json_structure()


@app.post("/api/demo")
def api_load_demo_data():
    """Seeds the database with representative mock data."""
    # Clear existing
    student_db.clear()
    
    # Eligible: CGPA >= 7, has Python
    add_student_to_db(
        dept="CS", 
        roll=101, 
        name="Alex Mercer", 
        cgpa=9.2, 
        role="Backend Developer",
        projects=["E-Commerce API", "Chat System"], 
        skills=["Python", "FastAPI", "PostgreSQL", "Python", "Docker"]  # Python is duplicated
    )
    
    # Eligible: CGPA >= 7, has Python
    add_student_to_db(
        dept="CS", 
        roll=102, 
        name="Priya Sharma", 
        cgpa=8.5, 
        role="AI Engineer",
        projects=["Neural Networks", "NLP Classifier"], 
        skills=["Python", "PyTorch", "Git", "Python", "NumPy"]  # Python is duplicated
    )
    
    # Ineligible: CGPA < 7, has Python
    add_student_to_db(
        dept="IT", 
        roll=201, 
        name="John Doe", 
        cgpa=6.8, 
        role="Fullstack Developer",
        projects=["Portfolio Website"], 
        skills=["Python", "HTML", "CSS", "JavaScript"]
    )
    
    # Ineligible: CGPA >= 7, lacks Python
    add_student_to_db(
        dept="EC", 
        roll=301, 
        name="Emily Stone", 
        cgpa=8.9, 
        role="Frontend Engineer",
        projects=["React Dashboard", "SaaS Landing Page"], 
        skills=["JavaScript", "React", "Tailwind CSS", "TypeScript"]
    )
    
    # Ineligible: CGPA < 7, lacks Python
    add_student_to_db(
        dept="ME", 
        roll=401, 
        name="Vikram Rao", 
        cgpa=5.9, 
        role="Product Designer",
        projects=["CAD Drone Model"], 
        skills=["SolidWorks", "Figma", "AutoCAD"]
    )
    
    return {"message": "Database seeded with 5 demo students.", "count": len(student_db)}


if __name__ == "__main__":
    import uvicorn
    # Start the server on port 8000
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
