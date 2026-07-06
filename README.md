# Algonex - Student Placement Readiness Management System

A Python and React-based Student Placement Readiness Management System built for Algonex. The system stores student profiles, evaluates their eligibility for placements, solves technical cohort challenges, and serves a responsive React web dashboard.

## System Features

- **Profile Portfolio Storage**: Stores student names, CGPAs (0-10), interested roles, and fixed IDs.
- **Dynamic Projects & Skills**: Stores multiple projects per student in Lists, and multiple skills in Sets.
- **Automatic Duplicate Skill Elimination**: Clean inputs by automatically removing duplicate skills utilizing Set uniqueness properties.
- **Placement Eligibility Check**: Checks eligibility dynamically based on:
  - CGPA $\ge 7.0$
  - Must have "Python" skill (case-insensitive check)
- **Interactive UI Dashboard**: Responsive dark-mode React interface featuring glassmorphic components, statistics cards, searchable directories, and interactive modals.
- **Modular Code**: Functions for each requirement, easily runnable as a standalone CLI script or REST API backend.

## Data Structures Utilized

- **Nested Dictionary**: Database mapped as `{ student_id_tuple: student_profile_dict }`.
- **Tuple**: Fixed student identification fields like `("CS", 101)`.
- **Set**: Automatically filters and holds unique skills.
- **List**: Stores multiple projects per student and represents serializable student data models.
- **Dictionary**: Represents individual student profile attributes.

---

## Getting Started

### Prerequisites

- Python 3.8+
- `fastapi` and `uvicorn` (for running the React web portal)

Install backend dependencies:
```bash
pip install fastapi uvicorn
```

### Option A: Running the Interactive Web Portal (FastAPI + React)

1. Start the FastAPI backend server:
   ```bash
   python main.py
   ```
2. Open your web browser and navigate to:
   [http://127.0.0.1:8000](http://127.0.0.1:8000)

3. Click **"Seed Demo Data"** to load the default candidates, use the **"Add Intern"** form to create new student profiles, search, filter, and inspect challenges.

### Option B: Running the Standalone CLI (Console Version)

1. Run the terminal demo script:
   ```bash
   python intern_manager.py
   ```
2. The terminal will initialize demo records, print the formatted cohort reports, and display solutions to all challenges.

---

## Cohort Challenges Resolved

1. **Count Students**: Returns total active enrollments.
2. **Find Topper**: Identifies the student profile with the highest CGPA.
3. **Display Unique Skills**: Synthesizes a unified, duplicate-free set of all technical skills represented across the cohort.
4. **Search Interns**: Searches profiles by name (case-insensitive substring match).
5. **JSON Conversion**: Serializes the nested database (including Tuple keys and Set values) into standard JSON.
