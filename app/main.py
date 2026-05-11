from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routes import resume
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Resume Analyzer API")
# ✅ ADD THIS BLOCK
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],  # ✅ EXACT frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# routes
app.include_router(resume.router, prefix="/api/resume")

# static files
app.mount("/generated", StaticFiles(directory="generated"), name="generated")

@app.get("/")
def root():
    return {"message": "API is running"}
