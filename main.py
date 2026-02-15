"""
Mini Resume Collector API
A FastAPI application for managing candidate resumes and information.
Author: Mohamed Sahad
Assignment: TensorLogic.ai - Stage 2 Technical Assessment
"""

from fastapi import FastAPI, UploadFile, File, Form, HTTPException, Query
from pydantic import BaseModel, Field, validator
from typing import List, Optional
from datetime import date, datetime
import uuid


# ============================================================================
# PYDANTIC MODELS (Data Validation)
# ============================================================================

class CandidateBase(BaseModel):
    """Base model for candidate data validation"""
    full_name: str = Field(..., min_length=1, max_length=100, description="Candidate's full name")
    dob: date = Field(..., description="Date of birth (YYYY-MM-DD)")
    contact_number: str = Field(..., min_length=10, max_length=15, description="Contact phone number")
    contact_address: str = Field(..., min_length=10, description="Contact address")
    education_qualification: str = Field(..., min_length=2, description="Educational qualification")
    graduation_year: int = Field(..., ge=1950, le=2030, description="Year of graduation")
    years_of_experience: int = Field(..., ge=0, le=50, description="Years of work experience")
    skill_set: List[str] = Field(..., min_items=1, description="List of skills")

    @validator("dob")
    def validate_dob(cls, v):
        """Ensure date of birth is in the past"""
        today = date.today()
        if v >= today:
            raise ValueError(
                f"Date of birth must be in the past. You entered: {v}, but today is {today}. "
                "Please enter a date before today."
            )
        
        # Optional: Check if DOB is too far in the past (e.g., 150 years old)
        year_150_ago = today.year - 150
        if v.year < year_150_ago:
            raise ValueError(
                f"Date of birth seems unrealistic. Please check the year: {v.year}"
            )
        
        return v



    @validator("skill_set")
    def validate_skills(cls, v):
        """Ensure skill set is not empty and contains valid strings"""
        if not v:
            raise ValueError("At least one skill is required")
        # Remove empty strings and duplicates
        cleaned_skills = list(set([skill.strip() for skill in v if skill.strip()]))
        if not cleaned_skills:
            raise ValueError("At least one valid skill is required")
        return cleaned_skills


class CandidateResponse(CandidateBase):
    """Response model for candidate data"""
    id: str
    resume_filename: str
    created_at: datetime

    class Config:
        json_schema_extra = {
            "example": {
                "id": "550e8400-e29b-41d4-a716-446655440000",
                "full_name": "John Doe",
                "dob": "1998-05-15",
                "contact_number": "+919876543210",
                "contact_address": "123 Main Street, Chennai",
                "education_qualification": "B.Tech Computer Science",
                "graduation_year": 2020,
                "years_of_experience": 3,
                "skill_set": ["Python", "FastAPI", "Docker"],
                "resume_filename": "john_resume.pdf",
                "created_at": "2026-02-15T10:30:00"
            }
        }


class CandidateCreateResponse(CandidateResponse):
    """Response model for candidate creation"""
    message: str


class CandidateListResponse(BaseModel):
    """Response model for listing candidates"""
    total: int
    candidates: List[CandidateResponse]


class HealthResponse(BaseModel):
    """Response model for health check"""
    status: str
    timestamp: datetime


class DeleteResponse(BaseModel):
    """Response model for delete operation"""
    message: str
    deleted_id: str


# ============================================================================
# IN-MEMORY STORAGE
# ============================================================================

# Dictionary to store candidates: {id: candidate_data}
candidates_db = {}


# ============================================================================
# FASTAPI APPLICATION
# ============================================================================

# CRITICAL: Instance MUST be named 'app' for automated testing
app = FastAPI(
    title="Mini Resume Collector API",
    description="REST API for managing candidate resumes and information",
    version="1.0.0",
    contact={
        "name": "Mohamed Sahad ",
        "email": "mohamedsahadm786@gmail.com"
    }
)


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def validate_resume_file(file: UploadFile) -> None:
    """
    Validate uploaded resume file type.
    
    Args:
        file: Uploaded file object
        
    Raises:
        HTTPException: If file type is not allowed
    """
    allowed_content_types = [
        "application/pdf",  # PDF
        "application/msword",  # DOC
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"  # DOCX
    ]
    
    if file.content_type not in allowed_content_types:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type. Only PDF, DOC, and DOCX files are allowed. Got: {file.content_type}"
        )
    
    # Optional: Check file size (10MB limit)
    # Note: This is approximate (I place it my own)
    if hasattr(file, 'size') and file.size and file.size > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=400,
            detail="File size exceeds 10MB limit"
        )


def filter_candidates(
    skill: Optional[str] = None,
    experience: Optional[int] = None,
    graduation_year: Optional[int] = None
) -> List[dict]:
    """
    Filter candidates based on provided criteria.
    
    Args:
        skill: Skill(s) to filter by (case-insensitive). 
               Can be single skill "Python" or multiple "Python,SQL,AI"
        experience: Years of experience to filter by (exact match)
        graduation_year: Graduation year to filter by (exact match)
        
    Returns:
        List of filtered candidate dictionaries
    """
    results = []
    
    # Process skill filter - handle both single and comma-separated skills
    required_skills = []
    if skill is not None:
        # Split by comma and clean up
        required_skills = [s.strip().lower() for s in skill.split(',') if s.strip()]
    
    for candidate in candidates_db.values():
        # Apply filters with AND logic
        
        # Filter by skill(s) - candidate must have ALL required skills
        if required_skills:
            candidate_skills_lower = [s.lower() for s in candidate["skill_set"]]
            # Check if candidate has ALL required skills
            has_all_skills = all(
                req_skill in candidate_skills_lower 
                for req_skill in required_skills
            )
            if not has_all_skills:
                continue
        
        # Filter by experience (exact match)
        if experience is not None:
            if candidate["years_of_experience"] != experience:
                continue
        
        # Filter by graduation year (exact match)
        if graduation_year is not None:
            if candidate["graduation_year"] != graduation_year:
                continue
        
        # If all filters pass, add to results
        results.append(candidate)
    
    return results


# ============================================================================
# API ENDPOINTS
# ============================================================================

@app.get(
    "/health",
    response_model=HealthResponse,
    tags=["Health"],
    summary="Health Check",
    description="Check if the API is running and healthy"
)
async def health_check():
    """
    Health check endpoint.
    Returns status and current timestamp.
    """
    return {
        "status": "healthy",
        "timestamp": datetime.now()
    }


@app.post(
    "/candidates/",
    response_model=CandidateCreateResponse,
    status_code=201,
    tags=["Candidates"],
    summary="Create New Candidate",
    description="Upload a new candidate with resume and personal information"
)
async def create_candidate(
    full_name: str = Form(...),
    dob: date = Form(...),
    contact_number: str = Form(...),
    contact_address: str = Form(...),
    education_qualification: str = Form(...),
    graduation_year: int = Form(...),
    years_of_experience: int = Form(...),
    skill_set: List[str] = Form(..., description="List of skills - add each skill separately"),
    resume: UploadFile = File(...)
):
    """
    Create a new candidate entry with resume upload.
    
    Required fields:
    - full_name: Candidate's full name
    - dob: Date of birth (YYYY-MM-DD format)
    - contact_number: Phone number
    - contact_address: Full address
    - education_qualification: Educational background
    - graduation_year: Year of graduation (1950-2030)
    - years_of_experience: Work experience in years (0-50)
    - skill_set: List of skills (at least one required)
    - resume: Resume file (PDF/DOC/DOCX, max 10MB)
    
    Returns:
    - Created candidate data with unique ID
    """
    
    # Validate resume file
    validate_resume_file(resume)
    
    # Read resume file content
    resume_content = await resume.read()
    
    # Validate candidate data using Pydantic model
    # Process skill_set: handle both comma-separated strings and individual items
    processed_skills = []
    for skill in skill_set:
        # If skill contains comma, split it
        if ',' in skill:
            processed_skills.extend([s.strip() for s in skill.split(',') if s.strip()])
        else:
            if skill.strip():
                processed_skills.append(skill.strip())
    
    # Remove duplicates while preserving order
    processed_skills = list(dict.fromkeys(processed_skills))
    
    # Validate candidate data using Pydantic model
    try:
        candidate_data = CandidateBase(
            full_name=full_name,
            dob=dob,
            contact_number=contact_number,
            contact_address=contact_address,
            education_qualification=education_qualification,
            graduation_year=graduation_year,
            years_of_experience=years_of_experience,
            skill_set=processed_skills
        )
    except Exception as e:
        raise HTTPException(status_code=422, detail=str(e))
    
    # Generate unique ID
    candidate_id = str(uuid.uuid4())
    
    # Store candidate in memory
    candidate_record = {
        "id": candidate_id,
        "full_name": candidate_data.full_name,
        "dob": candidate_data.dob,
        "contact_number": candidate_data.contact_number,
        "contact_address": candidate_data.contact_address,
        "education_qualification": candidate_data.education_qualification,
        "graduation_year": candidate_data.graduation_year,
        "years_of_experience": candidate_data.years_of_experience,
        "skill_set": candidate_data.skill_set,
        "resume_filename": resume.filename,
        "resume_content": resume_content,
        "resume_content_type": resume.content_type,
        "created_at": datetime.now()
    }
    
    candidates_db[candidate_id] = candidate_record
    
    # Return response (without binary resume content)
    return {
        "id": candidate_record["id"],
        "full_name": candidate_record["full_name"],
        "dob": candidate_record["dob"],
        "contact_number": candidate_record["contact_number"],
        "contact_address": candidate_record["contact_address"],
        "education_qualification": candidate_record["education_qualification"],
        "graduation_year": candidate_record["graduation_year"],
        "years_of_experience": candidate_record["years_of_experience"],
        "skill_set": candidate_record["skill_set"],
        "resume_filename": candidate_record["resume_filename"],
        "created_at": candidate_record["created_at"],
        "message": "Candidate created successfully"
    }


@app.get(
    "/candidates/",
    response_model=CandidateListResponse,
    tags=["Candidates"],
    summary="List All Candidates",
    description="Retrieve all candidates with optional filtering"
)
async def list_candidates(
    skill: Optional[str] = Query(None, description="Filter by skill(s). Single: 'Python' or Multiple: 'Python,SQL,AI' (case-insensitive, must have ALL)"),
    experience: Optional[int] = Query(None, description="Filter by years of experience (exact match)", ge=0, le=50),
    graduation_year: Optional[int] = Query(None, description="Filter by graduation year (exact match)", ge=1950, le=2030)
):
    """
    List all candidates with optional filters.
    
    Query parameters (all optional):
    - skill: Filter by skill name (case-insensitive)
      * Single skill: 'Python' - finds candidates with Python
      * Multiple skills: 'Python,SQL,AI' - finds candidates with ALL three skills
    - experience: Filter by years of experience (exact match)
    - graduation_year: Filter by graduation year (exact match)
    
    Multiple filters use AND logic (all must match).
    
    Examples:
    - /candidates/?skill=Python - Has Python
    - /candidates/?skill=Python,SQL - Has BOTH Python AND SQL
    - /candidates/?skill=Python&experience=3 - Has Python AND 3 years experience
    
    Returns:
    - List of candidates matching the filters
    - Total count of matching candidates
    """
    
    # Apply filters
    filtered_candidates = filter_candidates(
        skill=skill,
        experience=experience,
        graduation_year=graduation_year
    )
    
    # Prepare response (exclude binary resume content)
    candidates_list = []
    for candidate in filtered_candidates:
        candidates_list.append({
            "id": candidate["id"],
            "full_name": candidate["full_name"],
            "dob": candidate["dob"],
            "contact_number": candidate["contact_number"],
            "contact_address": candidate["contact_address"],
            "education_qualification": candidate["education_qualification"],
            "graduation_year": candidate["graduation_year"],
            "years_of_experience": candidate["years_of_experience"],
            "skill_set": candidate["skill_set"],
            "resume_filename": candidate["resume_filename"],
            "created_at": candidate["created_at"]
        })
    
    return {
        "total": len(candidates_list),
        "candidates": candidates_list
    }


@app.get(
    "/candidates/{candidate_id}",
    response_model=CandidateResponse,
    tags=["Candidates"],
    summary="Get Candidate by ID",
    description="Retrieve a specific candidate's details by their unique ID"
)
async def get_candidate(candidate_id: str):
    """
    Get a specific candidate by their unique ID.
    
    Path parameter:
    - candidate_id: Unique UUID of the candidate
    
    Returns:
    - Complete candidate information
    
    Raises:
    - 404: If candidate not found
    """
    
    # Check if candidate exists
    if candidate_id not in candidates_db:
        raise HTTPException(
            status_code=404,
            detail=f"Candidate with ID {candidate_id} not found"
        )
    
    candidate = candidates_db[candidate_id]
    
    # Return candidate data (exclude binary resume content)
    return {
        "id": candidate["id"],
        "full_name": candidate["full_name"],
        "dob": candidate["dob"],
        "contact_number": candidate["contact_number"],
        "contact_address": candidate["contact_address"],
        "education_qualification": candidate["education_qualification"],
        "graduation_year": candidate["graduation_year"],
        "years_of_experience": candidate["years_of_experience"],
        "skill_set": candidate["skill_set"],
        "resume_filename": candidate["resume_filename"],
        "created_at": candidate["created_at"]
    }


@app.delete(
    "/candidates/{candidate_id}",
    response_model=DeleteResponse,
    tags=["Candidates"],
    summary="Delete Candidate",
    description="Delete a candidate from the system"
)
async def delete_candidate(candidate_id: str):
    """
    Delete a candidate by their unique ID.
    
    Path parameter:
    - candidate_id: Unique UUID of the candidate
    
    Returns:
    - Confirmation message with deleted candidate ID
    
    Raises:
    - 404: If candidate not found
    """
    
    # Check if candidate exists
    if candidate_id not in candidates_db:
        raise HTTPException(
            status_code=404,
            detail=f"Candidate with ID {candidate_id} not found"
        )
    
    # Delete candidate
    del candidates_db[candidate_id]
    
    return {
        "message": "Candidate deleted successfully",
        "deleted_id": candidate_id
    }


# ============================================================================
# APPLICATION ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)