from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from app.services.parser import parse_resume
from app.services.analyzer import analyze_resume
from app.services.generator import generate_resume
from fastapi.responses import FileResponse
import os
import traceback

router = APIRouter()

# # ================= 4. SIGNUP =================
# users_db = {}  # ⚠️ temporary in-memory storage

# @router.post("/signup")
# async def signup(data: dict):
#     email = data.get("email")
#     password = data.get("password")

#     if not email or not password:
#         raise HTTPException(status_code=400, detail="Email and password required")

#     if email in users_db:
#         raise HTTPException(status_code=400, detail="User already exists")

#     users_db[email] = password

#     return {"message": "User created successfully"}


# # ================= 5. LOGIN =================
# @router.post("/login")
# async def login(data: dict):
#     email = data.get("email")
#     password = data.get("password")

#     if email not in users_db or users_db[email] != password:
#         raise HTTPException(status_code=401, detail="Invalid credentials")

#     return {
#         "message": "Login successful",
#         "user": {
#             "email": email
#         }
#     }

# ================= 1. UPLOAD + PARSE RESUME =================
@router.post("/upload")
async def upload_resume(
    file: UploadFile = File(...),
    job_role: str = Form(...)
):
    if not file.filename.endswith((".pdf", ".docx")):
        raise HTTPException(status_code=400, detail="Only PDF and DOCX files are allowed")

    try:
        text = await parse_resume(file)

        if not text.strip():
            raise HTTPException(status_code=400, detail="Could not extract text from file")

        analysis = analyze_resume(text, job_role)

        return {
            "resume_text": text,
            "analysis": analysis
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ================= 2. ANALYZE (TEXT INPUT) =================
@router.post("/analyze")
async def analyze(data: dict):
    resume_text = data.get("resume_text")
    job_role    = data.get("job_role", "software engineer")

    if not resume_text:
        raise HTTPException(status_code=400, detail="resume_text is required")

    try:
        result = analyze_resume(resume_text, job_role)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ================= 3. GENERATE IMPROVED RESUME =================
@router.post("/generate")
async def generate(data: dict):
    print("🚀 GENERATE ROUTE HIT")

    resume_text = data.get("resume_text")
    job_role    = data.get("job_role", "software engineer")

    if not resume_text:
        raise HTTPException(status_code=400, detail="resume_text is required")

    try:
        # Step 1: Analyze resume
        analysis = analyze_resume(resume_text, job_role)

        # Step 2: Extract user details
        name     = data.get("name", "YOUR NAME")
        email    = data.get("email", "")
        phone    = data.get("phone", "")
        linkedin = data.get("linkedin", "")
        github   = data.get("github", "")
        template = data.get("template", "classic")  # classic | modern | minimal

        print(f"👤 Name: {name} | Role: {job_role} | Template: {template}")

        # Step 3: Generate DOCX
        file_path = generate_resume(
            text=resume_text,
            name=name,
            email=email,
            phone=phone,
            job_role=job_role,
            linkedin=linkedin,
            github=github,
            template=template,
            suggestions=analysis.get("suggestions", [])
        )

        print("✅ Generated file:", file_path)

        # Step 4: Return DOCX as download
        return FileResponse(
            path=file_path,
            media_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document',
            filename=f"{name.replace(' ', '_')}_Resume.docx"
        )

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))