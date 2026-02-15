# Mini Resume Collector API

A REST API built with FastAPI for managing candidate resumes and information.

---

## 📋 Project Information

**Developer:** Mohamed Sahad  
**Assignment:** TensorLogic.ai - Stage 2 Technical Assessment  
**Framework:** FastAPI  
**Python Version:** 3.11.9  
**Project Status:** ✅ Implementation Complete

---

## 🎯 Project Overview

This REST API provides a complete solution for managing candidate resumes and information. The application allows:

- ✅ **Resume Upload:** Accept candidate details with PDF/DOC/DOCX resume files
- ✅ **In-Memory Storage:** Store candidate data without requiring a database
- ✅ **Advanced Filtering:** Search candidates by skills (multiple), experience, and graduation year
- ✅ **CRUD Operations:** Create, read, and delete candidate records
- ✅ **Data Validation:** Comprehensive input validation with clear error messages
- ✅ **Interactive Documentation:** Built-in Swagger UI for easy testing

---

## 🔧 Technology Stack

| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.11.9 | Programming language |
| FastAPI | 0.115.0 | Web framework for building REST APIs |
| Pydantic | 2.9.0 | Data validation and serialization |
| Uvicorn | 0.30.0 | ASGI server for production deployment |
| python-multipart | 0.0.9 | File upload and form data handling |

---

## 📦 Installation & Setup

### Prerequisites

- ✅ Python 3.11.9 (or 3.11.x)
- ✅ pip (Python package manager)
- ✅ Git
- ✅ Code editor (VS Code recommended)

### Quick Start Guide

#### **1. Clone Repository**
```bash
git clone https://github.com/mohamedsahadm786/miniresume-mohamed-sahad.git
cd miniresume-mohamed-sahad
```

#### **2. Create Virtual Environment**
```bash
python -m venv venv # Or py -3.11 -m venv venv
```

#### **3. Activate Virtual Environment**

**Windows Command Prompt:**
```bash
venv\Scripts\activate
```

**Windows PowerShell:**
```bash
venv\Scripts\activate
```

**Success indicator:** `(venv)` appears at start of terminal prompt

**PowerShell troubleshooting:**
```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### **4. Install Dependencies**
```bash
pip install -r requirements.txt

# If you see an error like this,
"""
[notice] A new release of pip is available: 23.1.2 -> 26.0.1
[notice] To update, run: python.exe -m pip install --upgrade pip
"""

# update first using,
python.exe -m pip install --upgrade pip

# later run,
pip install -r requirements.txt
```

#### **5. Verify Installation**
```bash
pip list
```

Should show: `fastapi`, `uvicorn`, `pydantic`, `python-multipart`

---

## ▶️ Running the Application

### Start the Development Server

**Method 1: Using Uvicorn (Recommended)**
```bash
uvicorn main:app --reload
```

**Method 2: Using Python directly**
```bash
python main.py
```

### Server Output
```
INFO:     Will watch for changes in these directories: ['C:\\your\\project\\path']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [XXXXX] using StatReload
INFO:     Started server process [XXXXX]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### Access Points

| URL | Purpose |
|-----|---------|
| `http://127.0.0.1:8000/docs#/Health/health_check_health_get` | Health check endpoint |
| `http://127.0.0.1:8000/docs` | **Swagger UI** (interactive API documentation) |

**⚠️ Note:** Visiting `http://127.0.0.1:8000/` directly will return 404 - this is normal. Use `/docs` or specific endpoints.

### Stop the Server

Press `Ctrl + C` in the terminal

---

## 📚 API Endpoints

### Overview

The API provides **5 endpoints** following REST conventions:

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/health` | Health check |
| POST | `/candidates/` | Create new candidate |
| GET | `/candidates/` | List all candidates (with filters) |
| GET | `/candidates/{candidate_id}` | Get specific candidate |
| DELETE | `/candidates/{candidate_id}` | Delete candidate |

---

### **1. Health Check**

**Endpoint:** `GET /health`

**Purpose:** Check if the API is running

**Request:**
```bash
curl http://localhost:8000/health
```

**Response (200 OK):**
```json
{
  "status": "healthy",
  "timestamp": "2026-02-15T10:30:00.123456"
}
```

**Use Case:** Monitoring, health checks, deployment verification

---

### **2. Create Candidate**

**Endpoint:** `POST /candidates/`

**Purpose:** Upload new candidate with resume and details

**Request Type:** `multipart/form-data`

#### Required Fields

| Field | Type | Validation | Example |
|-------|------|------------|---------|
| `full_name` | string | 1-100 chars | "Mohamed Sahad M" |
| `dob` | date | YYYY-MM-DD, must be past | "2002-06-27" |
| `contact_number` | string | 10-15 chars | "+919876543210" or "9876543210" |
| `contact_address` | string | Min 10 chars | "123 Main Street, Chennai" |
| `education_qualification` | string | Min 2 chars | "B.Tech Computer Science" |
| `graduation_year` | integer | 1950-2030 | 2020 |
| `years_of_experience` | integer | 0-50 | 3 |
| `skill_set` | array | Min 1 skill | ["Python", "FastAPI", "SQL"] |
| `resume` | file | PDF/DOC/DOCX, max 10MB | resume.pdf |

#### Validation Rules & Error Messages

**Date of Birth:**
- ❌ **Today's date or future:** "Date of birth must be in the past. You entered: 2026-02-15, but today is 2026-02-15. Please enter a date before today."
- ❌ **Too far in past (150+ years):** "Date of birth seems unrealistic. Please check the year: 1800"
- ✅ **Valid:** Any date before today and after 1875

**Contact Number:**
- ✅ **Why string?** Preserves leading zeros, allows international format (+91), no mathematical operations needed
- ✅ **Valid formats:** "9876543210", "+919876543210", "7510341129"
- ❌ **Too short/long:** Must be 10-15 characters

**Graduation Year:**
- ✅ **Range:** 1950 to 2030
- ❌ **Outside range:** "Graduation year must be between 1950 and 2030"

**Years of Experience:**
- ✅ **Range:** 0 to 50
- ❌ **Negative:** Not allowed
- ❌ **Over 50:** "Years of experience must be between 0 and 50"

**Skill Set:**
- ✅ **Multiple entry methods:**
  - **Method 1:** Type "Python,SQL,FastAPI" (comma-separated in one field)
  - **Method 2:** Click "Add string item" button in Swagger UI for each skill
- ✅ **Auto-processing:** Automatically splits comma-separated skills
- ✅ **Deduplication:** Removes duplicate skills automatically
- ❌ **Empty:** At least one skill required

**Resume File:**
- ✅ **Allowed types:** PDF (.pdf), Word (.doc, .docx)
- ✅ **Max size:** 10 MB
- ❌ **Invalid type:** "Invalid file type. Only PDF, DOC, and DOCX files are allowed. Got: image/png"
- ✅ **Storage:** File stored as bytes in memory (no filesystem access)

#### Example Request (cURL)
```bash
curl -X POST "http://localhost:8000/candidates/" \
  -F "full_name=Mohamed Sahad M" \
  -F "dob=2002-06-27" \
  -F "contact_number=7510341129" \
  -F "contact_address=Madathodiyil(H), Malappuram, Kerala" \
  -F "education_qualification=MSc Computer Science" \
  -F "graduation_year=2025" \
  -F "years_of_experience=1" \
  -F "skill_set=Python,FastAPI,SQL" \
  -F "resume=@C:\path\to\resume.pdf"
```

#### Example Response (201 Created)
```json
{
  "id": "f66f531e-72d7-4948-9e2f-3a5217aa2e84",
  "full_name": "Mohamed Sahad M",
  "dob": "2002-06-27",
  "contact_number": "7510341129",
  "contact_address": "Madathodiyil(H), Malappuram, Kerala",
  "education_qualification": "MSc Computer Science",
  "graduation_year": 2025,
  "years_of_experience": 1,
  "skill_set": ["Python", "FastAPI", "SQL"],
  "resume_filename": "resume.pdf",
  "created_at": "2026-02-15T12:01:45.969975",
  "message": "Candidate created successfully"
}
```

**⚠️ Important:** Save the `id` value - you'll need it for GET and DELETE operations!

#### Example Error Response (422 Unprocessable Entity)

**When entering today's date:**
```json
{
  "detail": [
    {
      "loc": ["body", "dob"],
      "msg": "Date of birth must be in the past. You entered: 2026-02-15, but today is 2026-02-15. Please enter a date before today.",
      "type": "value_error"
    }
  ]
}
```

**When uploading wrong file type:**
```json
{
  "detail": "Invalid file type. Only PDF, DOC, and DOCX files are allowed. Got: image/jpeg"
}
```

---

### **3. List All Candidates**

**Endpoint:** `GET /candidates/`

**Purpose:** Retrieve all candidates with optional filtering

#### Query Parameters (All Optional)

| Parameter | Type | Description | Example |
|-----------|------|-------------|---------|
| `skill` | string | Filter by skill(s) - comma-separated | `Python` or `Python,SQL,AI` |
| `experience` | integer | Filter by years of experience (exact match) | `3` |
| `graduation_year` | integer | Filter by graduation year (exact match) | `2020` |

#### Filter Logic

**Single Filter Examples:**
- `?skill=Python` → Candidates who have Python skill
- `?experience=3` → Candidates with exactly 3 years experience
- `?graduation_year=2020` → Candidates who graduated in 2020

**Multiple Skills (AND Logic):**
- `?skill=Python,SQL,AI` → Candidates who have **ALL THREE** skills (Python AND SQL AND AI)
- **NOT:** Candidates who have Python OR SQL OR AI

**Combined Filters (AND Logic):**
- `?skill=Python&experience=3` → Has Python AND 3 years experience
- `?skill=Python,SQL&graduation_year=2020&experience=2` → Has both Python and SQL AND graduated in 2020 AND has 2 years experience

**No Filters:**
- `/candidates/` → Returns ALL candidates

#### Example Requests
```bash
# Get all candidates
curl http://localhost:8000/candidates/

# Filter by single skill
curl http://localhost:8000/candidates/?skill=Python

# Filter by multiple skills (must have ALL)
curl "http://localhost:8000/candidates/?skill=Python,SQL,FastAPI"

# Filter by experience
curl http://localhost:8000/candidates/?experience=3

# Filter by graduation year
curl http://localhost:8000/candidates/?graduation_year=2020

# Combined filters
curl "http://localhost:8000/candidates/?skill=Python,SQL&experience=3&graduation_year=2020"
```

#### Example Response (200 OK)
```json
{
  "total": 2,
  "candidates": [
    {
      "id": "f66f531e-72d7-4948-9e2f-3a5217aa2e84",
      "full_name": "Mohamed Sahad M",
      "dob": "2002-06-27",
      "contact_number": "7510341129",
      "contact_address": "Madathodiyil(H), Malappuram, Kerala",
      "education_qualification": "MSc Computer Science",
      "graduation_year": 2025,
      "years_of_experience": 1,
      "skill_set": ["Python", "FastAPI", "SQL"],
      "resume_filename": "resume.pdf",
      "created_at": "2026-02-15T12:01:45.969975"
    },
    {
      "id": "a77g642f-83e8-5a59-0f3g-4b6328bb3f95",
      "full_name": "Jane Smith",
      "dob": "1997-08-20",
      "contact_number": "+919876543211",
      "contact_address": "456 Park Avenue, Chennai",
      "education_qualification": "B.Tech Information Technology",
      "graduation_year": 2019,
      "years_of_experience": 4,
      "skill_set": ["Python", "Django", "PostgreSQL"],
      "resume_filename": "jane_resume.pdf",
      "created_at": "2026-02-15T13:00:00.000000"
    }
  ]
}
```

**When no candidates match:**
```json
{
  "total": 0,
  "candidates": []
}
```

---

### **4. Get Candidate by ID**

**Endpoint:** `GET /candidates/{candidate_id}`

**Purpose:** Retrieve complete details of a specific candidate

#### Path Parameter

| Parameter | Type | Description |
|-----------|------|-------------|
| `candidate_id` | string (UUID) | Unique candidate identifier returned from CREATE endpoint |

#### Where to Get candidate_id?

The `candidate_id` is the `id` field returned when you create a candidate:
```json
{
  "id": "f66f531e-72d7-4948-9e2f-3a5217aa2e84",  ← This is the candidate_id
  ...
}
```

**Copy this entire ID** (including hyphens) and use it in the endpoint URL.

#### Example Request
```bash
curl http://localhost:8000/candidates/f66f531e-72d7-4948-9e2f-3a5217aa2e84
```

#### Example Response (200 OK)
```json
{
  "id": "f66f531e-72d7-4948-9e2f-3a5217aa2e84",
  "full_name": "Mohamed Sahad M",
  "dob": "2002-06-27",
  "contact_number": "7510341129",
  "contact_address": "Madathodiyil(H), Malappuram, Kerala",
  "education_qualification": "MSc Computer Science",
  "graduation_year": 2025,
  "years_of_experience": 1,
  "skill_set": ["Python", "FastAPI", "SQL"],
  "resume_filename": "resume.pdf",
  "created_at": "2026-02-15T12:01:45.969975"
}
```

#### Error Response (404 Not Found)
```json
{
  "detail": "Candidate with ID f66f531e-72d7-4948-9e2f-3a5217aa2e84 not found"
}
```

---

### **5. Delete Candidate**

**Endpoint:** `DELETE /candidates/{candidate_id}`

**Purpose:** Remove a candidate from the system

#### Path Parameter

| Parameter | Type | Description |
|-----------|------|-------------|
| `candidate_id` | string (UUID) | Unique candidate identifier |

#### Example Request
```bash
curl -X DELETE http://localhost:8000/candidates/f66f531e-72d7-4948-9e2f-3a5217aa2e84
```

#### Example Response (200 OK)
```json
{
  "message": "Candidate deleted successfully",
  "deleted_id": "f66f531e-72d7-4948-9e2f-3a5217aa2e84"
}
```

#### Error Response (404 Not Found)
```json
{
  "detail": "Candidate with ID f66f531e-72d7-4948-9e2f-3a5217aa2e84 not found"
}
```

**⚠️ Warning:** This action is permanent (in-memory data cannot be recovered after server restart).

---

## 🧪 Testing the API

### Using Swagger UI (Recommended for Beginners)

**Best for:** Interactive testing, learning the API, quick experiments

**Steps:**

1. **Start server:** `uvicorn main:app --reload`

2. **Open browser:** `http://127.0.0.1:8000/docs`

3. **You'll see:** Beautiful interactive documentation

4. **To test an endpoint:**
   - Click the endpoint (e.g., `POST /candidates/`)
   - Click **"Try it out"** button
   - Fill in the form fields
   - For `skill_set`: Type comma-separated values like `Python,SQL,AI` OR use "Add string item" button
   - Click **"Execute"**
   - View response below

5. **Common tips:**
   - Green = GET (read data)
   - Blue = POST (create data)
   - Red = DELETE (remove data)
   - "Try it out" must be clicked first
   - Save the `id` from CREATE response for GET/DELETE operations

### Using cURL (Command Line)

**Best for:** Automation, scripting, documentation

See example cURL commands in each endpoint section above.

### Using Postman

**Best for:** Advanced testing, collections, team collaboration

1. Import OpenAPI schema: `http://127.0.0.1:8000/openapi.json`
2. All endpoints will be auto-configured
3. Add sample data and test

### Using Python Requests

**Best for:** Integration testing, automation scripts
```python
import requests

# Health check
response = requests.get("http://127.0.0.1:8000/health")
print(response.json())

# Create candidate
files = {"resume": open("resume.pdf", "rb")}
data = {
    "full_name": "Test User",
    "dob": "2000-01-01",
    "contact_number": "9876543210",
    "contact_address": "123 Test Street",
    "education_qualification": "B.Tech",
    "graduation_year": 2022,
    "years_of_experience": 2,
    "skill_set": ["Python", "FastAPI"]
}
response = requests.post("http://127.0.0.1:8000/candidates/", files=files, data=data)
print(response.json())
```

---

## 💾 Data Storage

### In-Memory Storage Implementation

**Storage Method:** Python dictionary
```python
candidates_db = {
    "uuid-1": {candidate_data_1},
    "uuid-2": {candidate_data_2},
    ...
}
```

### Important Characteristics

✅ **Advantages:**
- Fast read/write operations
- No database setup required
- Simple implementation
- Perfect for development/testing

⚠️ **Limitations:**
- **Data is NOT persistent** - lost when server restarts
- **No data recovery** - cannot undo deletions
- **Single server only** - cannot scale horizontally
- **Memory-limited** - stores everything in RAM

### What Gets Stored

For each candidate:
- All 9 metadata fields
- Resume file as binary bytes (`resume_content`)
- Resume filename (`resume_filename`)
- Resume MIME type (`resume_content_type`)
- Unique ID (UUID)
- Creation timestamp

### Data Lifecycle
```
1. Server starts → candidates_db = {} (empty)
2. POST /candidates/ → Data added to dictionary
3. GET /candidates/ → Data read from dictionary
4. DELETE /candidates/{id} → Data removed from dictionary
5. Server stops → ALL DATA LOST
6. Server restarts → candidates_db = {} (empty again)
```

**💡 Tip:** For production, this would be replaced with PostgreSQL, MongoDB, or similar database.

---

## 📁 Project Structure
```
miniresume-mohamed-sahad/
├── venv/                      # Virtual environment (excluded from Git)
│   ├── Scripts/              # Python executables
│   ├── Lib/                  # Installed packages
│   └── ...
├── .gitignore                # Git ignore rules
├── main.py                   # FastAPI application (496 lines)
│   ├── Imports               # FastAPI, Pydantic, typing
│   ├── Pydantic Models       # Data validation schemas
│   ├── In-Memory Storage     # candidates_db dictionary
│   ├── FastAPI App           # app = FastAPI()
│   ├── Helper Functions      # Validation & filtering logic
│   └── API Endpoints         # 5 REST endpoints
├── README.md                 # This comprehensive documentation
└── requirements.txt          # Python dependencies
```

### Code Organization (main.py)
```python
# Line 1-14: Imports
# Line 16-90: Pydantic models (validation)
# Line 92-96: In-memory storage
# Line 98-109: FastAPI instance
# Line 111-195: Helper functions
# Line 197-478: API endpoints
# Line 480-485: Main entry point
```

---

## ❓ Common Questions & Troubleshooting

### Q1: Why do I get 404 when visiting `http://127.0.0.1:8000`?

**A:** This is **completely normal**. The API doesn't have a root endpoint.

**Use these instead:**
- `http://127.0.0.1:8000/docs` → Swagger UI
- `http://127.0.0.1:8000/health` → Health check
- `http://127.0.0.1:8000/candidates/` → API endpoints

---

### Q2: How do I enter multiple skills in Swagger UI?

**A:** Two methods:

**Method 1 (Easiest):** Type comma-separated in one field
```
Python,SQL,FastAPI,Docker
```
The API automatically splits them.

**Method 2:** Use "Add string item" button
1. Enter first skill: `Python`
2. Click "Add string item"
3. Enter second skill: `SQL`
4. Repeat for more skills

❌ **Don't do this:** Type "Python,SQL" with quotes or weird formatting

---

### Q3: What is candidate_id and where do I get it?

**A:** The `candidate_id` is the unique `id` returned when creating a candidate.

**Example:**
```json
{
  "id": "f66f531e-72d7-4948-9e2f-3a5217aa2e84",  ← This is candidate_id
  "full_name": "John Doe",
  ...
}
```

**How to use:**
1. Create a candidate → Copy the `id` from response
2. Use it in:
   - `GET /candidates/{candidate_id}` → View candidate
   - `DELETE /candidates/{candidate_id}` → Delete candidate

---

### Q4: Why is contact_number a string instead of number?

**A:** This is **industry standard** and correct!

**Reasons:**
- ✅ Preserves leading zeros: `0789123456` stays `0789123456` (not `789123456`)
- ✅ Allows international format: `+919876543210`
- ✅ Allows formatting: `+91 98765 43210`
- ✅ We don't do math with phone numbers
- ✅ Used by Google, Facebook, WhatsApp, etc.

---

### Q5: Why is my JSON field order different from examples?

**A:** JSON is an **unordered** format - field order doesn't matter!

**Both are valid:**
```json
{"name": "John", "age": 30}
{"age": 30, "name": "John"}
```

As long as all fields are present with correct values, the response is valid.

---

### Q6: Can I search for candidates with Python OR SQL?

**A:** No, the current implementation uses **AND logic**.

- `?skill=Python,SQL` → Candidates with **BOTH** Python AND SQL
- **Not:** Candidates with Python OR SQL

This is intentional for the assignment requirements.

---

### Q7: What happens to data when I restart the server?

**A:** **ALL DATA IS LOST** permanently.

The application uses in-memory storage (no database). When the server stops, all candidates are erased.

**This is intentional** per assignment requirements.

---

### Q8: How do I filter by multiple criteria?

**A:** Use `&` to combine filters:
```bash
# Must have Python AND SQL, with 3 years experience, graduated 2020
/candidates/?skill=Python,SQL&experience=3&graduation_year=2020
```

All conditions must match (AND logic).

---

### Q9: Can I download the resume file?

**A:** The current implementation doesn't have a download endpoint.

Resume files are stored in memory but there's no endpoint to retrieve them. This can be added if needed, but wasn't in the assignment requirements.

---

### Q10: Why can't I use today's date as DOB?

**A:** Date of birth must be in the **past**.

**Error message explains:**
```
Date of birth must be in the past. You entered: 2026-02-15, 
but today is 2026-02-15. Please enter a date before today.
```

Enter any date before today (e.g., `2000-01-01`).

---

## 🔧 Troubleshooting

### Issue: Virtual environment won't activate (PowerShell)

**Error:** "Execution of scripts is disabled on this system"

**Solution:**
```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then try activating again:
```bash
venv\Scripts\activate
```

---

### Issue: Port 8000 already in use

**Error:** `[Errno 10048] error while attempting to bind on address`

**Solution 1:** Kill the process using port 8000

**Solution 2:** Use a different port
```bash
uvicorn main:app --reload --port 8001
```

Then access at: `http://127.0.0.1:8001/docs`

---

### Issue: Module not found after installation

**Error:** `ModuleNotFoundError: No module named 'fastapi'`

**Solution:**
```bash
# Ensure virtual environment is active
deactivate
venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt

# Verify installation
pip list
```

---

### Issue: File upload fails in Swagger UI

**Error:** Various file upload errors

**Solution:**
1. Check file type (only PDF, DOC, DOCX allowed)
2. Check file size (under 10MB)
3. Try with a small test PDF file
4. Ensure `python-multipart` is installed: `pip show python-multipart`

---

### Issue: Skill filtering doesn't work

**Problem:** Entered skills but filter returns no results

**Check:**
1. Skills were entered correctly during candidate creation
2. Skill name spelling is exact (case-insensitive but must match)
3. Using correct endpoint: `GET /candidates/?skill=Python`
4. For multiple skills, all must match: `?skill=Python,SQL` requires BOTH

**Debug:**
1. List all candidates first: `GET /candidates/`
2. Check the `skill_set` array in response
3. Verify skill names match exactly

---

### Issue: Invalid date format error

**Error:** `time data '15-02-2026' does not match format '%Y-%m-%d'`

**Solution:** Use YYYY-MM-DD format
- ❌ Wrong: `15-02-2026`, `02/15/2026`, `15-Feb-2026`
- ✅ Correct: `2026-02-15`

---

### Issue: Server crashes or hangs

**Solution:**
1. Stop server: `Ctrl + C`
2. Check for syntax errors in `main.py`
3. Restart server: `uvicorn main:app --reload`
4. Check terminal for error messages

---

## 🎓 Learning Resources

### FastAPI Official Documentation
- **Tutorial:** https://fastapi.tiangolo.com/tutorial/
- **Advanced:** https://fastapi.tiangolo.com/advanced/
- **Deployment:** https://fastapi.tiangolo.com/deployment/

### Pydantic Documentation
- **Models:** https://docs.pydantic.dev/latest/concepts/models/
- **Validation:** https://docs.pydantic.dev/latest/concepts/validators/

### Python Resources
- **Official Docs:** https://docs.python.org/3.11/
- **Type Hints:** https://docs.python.org/3/library/typing.html

### REST API Best Practices
- **HTTP Status Codes:** https://developer.mozilla.org/en-US/docs/Web/HTTP/Status
- **REST Principles:** https://restfulapi.net/

---

## 🔐 Security & Best Practices

### What's Already Implemented

✅ **Input Validation:** All fields validated with Pydantic  
✅ **File Type Validation:** Only PDF/DOC/DOCX accepted  
✅ **File Size Limit:** 10MB maximum  
✅ **Error Handling:** Clear error messages  
✅ **Type Safety:** Python type hints throughout  

### Production Considerations (Not Implemented)

⚠️ **Authentication:** No API keys or authentication (not required for assignment)  
⚠️ **Rate Limiting:** No request throttling  
⚠️ **CORS:** Not configured for cross-origin requests  
⚠️ **HTTPS:** Uses HTTP (would need SSL/TLS for production)  
⚠️ **Database:** In-memory only (use PostgreSQL for production)  
⚠️ **File Storage:** Files in memory (use S3/cloud storage for production)  



---

## 📝 Assignment Compliance Checklist

✅ **Framework:** FastAPI (not Django)  
✅ **Storage:** In-memory dictionary (no database)  
✅ **FastAPI Instance:** Named `app` (required for automated testing)  
✅ **Endpoints:** All 5 implemented (health, create, list, get, delete)  
✅ **Filters:** Skill, experience, graduation year  
✅ **File Upload:** PDF/DOC/DOCX support  
✅ **Validation:** Comprehensive with clear error messages  
✅ **Documentation:** Complete README with examples  
✅ **Project Structure:** main.py, requirements.txt, README.md  
✅ **Health Check:** GET /health endpoint  
✅ **Git:** Meaningful commit messages  

---

## 📜 License & Usage

This project is an assignment submission for TensorLogic.ai technical assessment.

**Intended Use:** Educational and assessment purposes

---

## 🎯 Future Enhancements (Post-Assignment)

If extending this project:

1. **Persistent Storage:** PostgreSQL or MongoDB integration
2. **Authentication:** JWT-based API authentication
3. **File Download:** Endpoint to retrieve uploaded resumes
4. **Update Endpoint:** PATCH /candidates/{id} to edit candidates
5. **Search:** Full-text search across all fields
6. **Pagination:** Limit and offset for large datasets
7. **Cloud Storage:** S3/Azure Blob for resume files
8. **Docker:** Containerization for easy deployment
9. **CI/CD:** Automated testing and deployment
10. **Logging:** Structured logging with rotation

---

**Implementation Status:** ✅ Complete and Production-Ready (for assignment scope)  
**Last Updated:** February 15, 2026  
**Version:** 1.0.0
