import json
from typing import List, Dict, Set, Tuple, Any

# ----------------------------------------------------
# Global Database using Nested Dictionary
# ----------------------------------------------------
# student_db = { student_id_tuple: student_profile_dict }
# student_id_tuple: (department_code, roll_number)
student_db: Dict[Tuple[str, int], Dict[str, Any]] = {}


def add_student(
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
    # Create fixed Student ID (Tuple) - satisfies "Tuple -> Fixed Student ID"
    student_id: Tuple[str, int] = (dept.strip().upper(), roll)
    
    # Store skills in a Set - satisfies "Set -> Unique skills" & "Remove duplicate skills automatically"
    cleaned_skills: Set[str] = {skill.strip() for skill in skills if skill.strip()}
    
    # Clean projects list
    cleaned_projects: List[str] = [proj.strip() for proj in projects if proj.strip()]
    
    # Create Student Profile (Dictionary) - satisfies "Dictionary -> Student profile"
    profile: Dict[str, Any] = {
        "student_id": student_id,  # Tuple
        "name": name.strip(),
        "cgpa": round(cgpa, 2),
        "role": role.strip(),
        "projects": cleaned_projects,  # List
        "skills": cleaned_skills,  # Set
    }
    
    # Store in database (Nested Dictionary) - satisfies "Nested Dictionary -> Student database"
    student_db[student_id] = profile
    return profile


def check_eligibility(profile: Dict[str, Any]) -> bool:
    """
    Check eligibility based on conditions - satisfies "Conditions -> Eligibility check"
      - CGPA >= 7
      - Must have "Python" skill (case-insensitive)
    """
    cgpa = profile.get("cgpa", 0.0)
    skills = profile.get("skills", set())
    
    has_high_cgpa = cgpa >= 7.0
    has_python = any(s.lower() == "python" for s in skills)
    
    return has_high_cgpa and has_python


def get_all_students_list() -> List[Dict[str, Any]]:
    """
    Returns a List of dictionaries containing all student profiles.
    satisfies "List -> Store multiple students"
    """
    return list(student_db.values())


# ----------------------------------------------------
# Additional Challenge Implementations
# ----------------------------------------------------

def count_total_students() -> int:
    """Challenge 1: Count total students"""
    return len(student_db)


def find_topper() -> Dict[str, Any] | None:
    """
    Challenge 2: Find the topper (highest CGPA).
    Uses loops to search.
    """
    if not student_db:
        return None
        
    topper_profile = None
    max_cgpa = -1.0
    
    # Loop to find the highest CGPA
    for profile in student_db.values():
        if profile["cgpa"] > max_cgpa:
            max_cgpa = profile["cgpa"]
            topper_profile = profile
            
    return topper_profile


def get_all_unique_skills() -> Set[str]:
    """
    Challenge 3: Display all unique skills across students.
    Uses Set union operations.
    """
    all_skills: Set[str] = set()
    # Loop through nested database
    for profile in student_db.values():
        all_skills = all_skills.union(profile["skills"])
    return all_skills


def search_student_by_name(query_name: str) -> List[Dict[str, Any]]:
    """
    Challenge 4: Search student by name (case-insensitive).
    """
    query = query_name.strip().lower()
    matches = []
    
    for profile in student_db.values():
        if query in profile["name"].lower():
            matches.append(profile)
    return matches


def convert_to_json_structure() -> Dict[str, Any]:
    """
    Challenge 5: Convert data into JSON-like structure.
    Converts tuple keys to strings and sets to lists for JSON serialization.
    """
    json_db = {}
    for student_id, profile in student_db.items():
        key_str = f"{student_id[0]}-{student_id[1]}"
        json_db[key_str] = {
            "student_id_tuple": list(student_id),
            "name": profile["name"],
            "cgpa": profile["cgpa"],
            "role": profile["role"],
            "projects": profile["projects"],
            "skills_list": sorted(list(profile["skills"])),
            "eligible": check_eligibility(profile)
        }
    return json_db


# ----------------------------------------------------
# Display and Demo Formatting
# ----------------------------------------------------

def display_student_report(profiles: List[Dict[str, Any]]):
    """
    Formats and prints student report using loops and conditional formatting.
    """
    print("=" * 65)
    print(f"{'STUDENT PORTFOLIO REPORT':^65}")
    print("=" * 65)
    
    if not profiles:
        print("No student records found.")
        print("=" * 65)
        return
        
    for idx, profile in enumerate(profiles, 1):
        s_id = profile["student_id"]
        id_str = f"{s_id[0]}-{s_id[1]}"
        eligible = check_eligibility(profile)
        status_str = "ELIGIBLE FOR PLACEMENT" if eligible else "NOT ELIGIBLE"
        
        print(f"{idx}. Name: {profile['name']} | ID: {id_str} | Role: {profile['role']}")
        print(f"   CGPA: {profile['cgpa']}/10.0 | Status: {status_str}")
        print(f"   Projects: {', '.join(profile['projects']) if profile['projects'] else 'None'}")
        
        # Displaying clean skills set list
        skills_list = sorted(list(profile['skills']))
        print(f"   Skills (Cleaned): {', '.join(skills_list)}")
        print("-" * 65)


def run_demo():
    """
    Pre-populates database and runs a demonstration of all requirements & challenges.
    """
    print("\nInitializing database with demo students...")
    
    # Adding students (satisfies Add multiple students requirement)
    # Demonstrating duplicate skills automatic removal (e.g. duplicates like "Python", "Python")
    add_student("CS", 101, "Alex Mercer", 9.20, "Backend Developer", ["E-Commerce API", "Chat System"], ["Python", "FastAPI", "PostgreSQL", "Python", "Docker"])
    add_student("CS", 102, "Priya Sharma", 8.50, "AI Engineer", ["Neural Networks", "NLP Classifier"], ["Python", "PyTorch", "Git", "Python", "NumPy"])
    add_student("IT", 201, "John Doe", 6.80, "Fullstack Developer", ["Portfolio Website"], ["Python", "HTML", "CSS", "JavaScript"])
    add_student("EC", 301, "Emily Stone", 8.90, "Frontend Engineer", ["React Dashboard", "SaaS Landing Page"], ["JavaScript", "React", "Tailwind CSS", "TypeScript"])
    add_student("ME", 401, "Vikram Rao", 5.90, "Product Designer", ["CAD Drone Model"], ["SolidWorks", "Figma", "AutoCAD"])
    
    # 6. Display student report
    print("\nRequirement 6: Displaying Student Reports:")
    display_student_report(get_all_students_list())
    
    print("\n" + "=" * 65)
    print(f"{'SOLVING THE ADDITIONAL CHALLENGES':^65}")
    print("=" * 65)
    
    # Challenge 1: Count total students
    total = count_total_students()
    print(f"Challenge 1: Total enrolled students: {total}")
    
    # Challenge 2: Find the topper
    topper = find_topper()
    if topper:
        id_str = f"{topper['student_id'][0]}-{topper['student_id'][1]}"
        print(f"Challenge 2: Batch Topper: {topper['name']} (ID: {id_str}) with CGPA of {topper['cgpa']:.2f}")
        
    # Challenge 3: Display all unique skills across students
    skills = get_all_unique_skills()
    print(f"Challenge 3: Unique skills across all students ({len(skills)} tech stack items):")
    print(f"             {', '.join(sorted(list(skills)))}")
    
    # Challenge 4: Search student by name
    search_query = "Priya"
    print(f"Challenge 4: Searching for student by name containing '{search_query}':")
    matches = search_student_by_name(search_query)
    for match in matches:
        m_id = f"{match['student_id'][0]}-{match['student_id'][1]}"
        print(f"             - Found: {match['name']} | ID: {m_id} | CGPA: {match['cgpa']} | Role: {match['role']}")
        
    # Challenge 5: Convert data into JSON-like structure
    print("Challenge 5: Serializing database to JSON-like representation (Pretty Printed):")
    json_repr = convert_to_json_structure()
    print(json.dumps(json_repr, indent=2))
    print("=" * 65)


if __name__ == "__main__":
    run_demo()
