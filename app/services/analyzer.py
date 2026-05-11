from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel
import re

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ResumeRequest(BaseModel):
    resume_text: str
    job_role: str


def analyze_resume(text, job_role="software engineer"):

    print("RAW ROLE INPUT:", job_role)

    text_lower = text.lower().strip()
    job_role = job_role.lower().strip()

    # ================================
    # 🎯 ROLE-BASED SKILLS
    # ================================
    role_skills = {

        # TECH
        "software engineer": [
            "python", "java", "git", "api", "sql",
            "docker", "aws", "oop", "debugging", "data structures"
        ],

        "frontend developer": [
            "react", "javascript", "html", "css", "tailwind",
            "redux", "responsive design", "ui", "dom", "webpack"
        ],

        "backend developer": [
            "python", "django", "flask", "node", "api",
            "sql", "mongodb", "authentication", "server", "rest"
        ],

        "full stack developer": [
            "react", "node", "mongodb", "express", "javascript",
            "api", "frontend", "backend", "deployment", "git"
        ],

        "data analyst": [
            "python", "sql", "excel", "power bi", "numpy",
            "pandas", "matplotlib", "seaborn",
            "data cleaning", "reporting"
        ],

        "data scientist": [
            "python", "machine learning", "pandas", "numpy",
            "scikit-learn", "tensorflow", "statistics",
            "modeling", "data preprocessing", "deep learning"
        ],

        "devops engineer": [
            "docker", "kubernetes", "aws", "ci/cd",
            "linux", "jenkins", "automation",
            "deployment", "monitoring", "scripting"
        ],

        "mobile developer": [
            "android", "kotlin", "flutter", "react native",
            "swift", "ui", "mobile apps",
            "debugging", "api integration", "play store"
        ],

        "ui/ux designer": [
            "figma", "adobe xd", "wireframe", "prototype",
            "ui", "ux", "user research",
            "design system", "usability", "interaction design"
        ],

        "data annotator": [
            "annotation", "data labeling", "tagging",
            "image annotation", "text annotation",
            "accuracy", "attention to detail",
            "quality check", "dataset", "classification"
        ],

        "quality analyst": [
            "testing", "qa", "manual testing", "automation",
            "selenium", "bug tracking", "test cases",
            "test plans", "regression testing", "jira"
        ],

        "research analyst": [
            "research", "analysis", "reporting",
            "data collection", "documentation",
            "market research", "insights",
            "excel", "presentation", "statistics"
        ],

        "business analyst": [
            "requirement analysis", "stakeholders",
            "documentation", "uml", "process mapping",
            "communication", "gap analysis",
            "agile", "jira", "workflow"
        ],

        "system analyst": [
            "system design", "analysis", "architecture",
            "requirements", "integration",
            "documentation", "technical specs",
            "testing", "evaluation", "optimization"
        ],

        "network engineer": [
            "networking", "tcp/ip", "routing",
            "switching", "firewall", "lan",
            "wan", "troubleshooting",
            "security", "configuration"
        ],

        "cybersecurity analyst": [
            "security", "penetration testing",
            "vulnerability", "encryption",
            "firewall", "risk assessment",
            "incident response", "network security",
            "compliance", "threat analysis"
        ],

        "cloud engineer": [
            "aws", "azure", "gcp", "cloud",
            "deployment", "virtualization",
            "containers", "scaling",
            "monitoring", "infrastructure"
        ],

        "database administrator": [
            "sql", "database", "mysql", "oracle",
            "backup", "recovery",
            "performance tuning", "indexing",
            "queries", "security"
        ],

        "machine learning engineer": [
            "machine learning", "python", "tensorflow",
            "pytorch", "model", "training",
            "data preprocessing", "feature engineering",
            "deployment", "evaluation"
        ],

        "ai engineer": [
            "ai", "deep learning", "nlp",
            "neural networks", "python",
            "tensorflow", "model",
            "training", "vision", "speech"
        ],

        "data engineer": [
            "etl", "pipeline", "spark",
            "big data", "hadoop",
            "data warehouse", "processing",
            "streaming", "sql", "optimization"
        ],

        "game developer": [
            "unity", "unreal", "c#",
            "game design", "physics",
            "animation", "graphics",
            "game logic", "debugging", "level design"
        ],

        "embedded engineer": [
            "c", "microcontroller", "iot",
            "embedded systems", "firmware",
            "hardware", "sensors",
            "real-time", "debugging", "electronics"
        ],

        "it support": [
            "troubleshooting", "support", "hardware",
            "software", "network",
            "installation", "maintenance",
            "customer service", "diagnostics", "helpdesk"
        ],

        # NON-TECH
        "technical writer": [
            "documentation", "writing", "manuals",
            "guides", "api docs", "content",
            "editing", "communication",
            "clarity", "tools"
        ],

        "product manager": [
            "product", "roadmap", "strategy",
            "agile", "stakeholders",
            "requirements", "market research",
            "planning", "vision", "execution"
        ],

        "project manager": [
            "management", "planning", "scrum",
            "agile", "timeline",
            "budget", "coordination",
            "risk management", "team", "delivery"
        ],

        "hr recruiter": [
            "recruitment", "hiring", "interview",
            "screening", "communication", "hr",
            "talent acquisition", "onboarding",
            "selection", "database"
        ],

        "digital marketer": [
            "seo", "marketing", "social media",
            "ads", "google ads",
            "analytics", "campaign",
            "branding", "content", "strategy"
        ],

        "content writer": [
            "writing", "content", "blog",
            "seo", "editing",
            "research", "copywriting",
            "grammar", "creativity", "publishing"
        ],

        "graphic designer": [
            "photoshop", "illustrator", "design",
            "branding", "typography",
            "layout", "creativity",
            "visuals", "color theory", "ui"
        ],

        "video editor": [
            "editing", "premiere pro", "after effects",
            "video", "cuts",
            "transitions", "color grading",
            "audio", "timeline", "export"
        ],

        "sales executive": [
            "sales", "negotiation", "client",
            "crm", "communication",
            "lead generation", "closing",
            "presentation", "targets", "relationship"
        ],

        "customer support": [
            "support", "communication", "customer service",
            "problem solving", "crm",
            "queries", "resolution",
            "helpdesk", "feedback", "service"
        ]
    }

    # ================================
    # 🧠 ROLE DETECTION
    # ================================
    if "data scientist" in job_role:
        role_key = "data scientist"

    elif "data analyst" in job_role:
        role_key = "data analyst"

    elif "annotator" in job_role:
        role_key = "data annotator"

    elif "quality" in job_role or "qa" in job_role:
        role_key = "quality analyst"

    elif "research" in job_role:
        role_key = "research analyst"

    elif "business analyst" in job_role:
        role_key = "business analyst"

    elif "system analyst" in job_role:
        role_key = "system analyst"

    elif "network" in job_role:
        role_key = "network engineer"

    elif "security" in job_role or "cyber" in job_role:
        role_key = "cybersecurity analyst"

    elif "cloud" in job_role:
        role_key = "cloud engineer"

    elif "database" in job_role or "dba" in job_role:
        role_key = "database administrator"

    elif "machine learning" in job_role:
        role_key = "machine learning engineer"

    elif "ai" in job_role:
        role_key = "ai engineer"

    elif "data engineer" in job_role:
        role_key = "data engineer"

    elif "game" in job_role:
        role_key = "game developer"

    elif "embedded" in job_role:
        role_key = "embedded engineer"

    elif "support" in job_role:
        role_key = "it support"

    elif "writer" in job_role:
        role_key = "technical writer"

    elif "product" in job_role:
        role_key = "product manager"

    elif "project" in job_role:
        role_key = "project manager"

    elif "hr" in job_role or "recruiter" in job_role:
        role_key = "hr recruiter"

    elif "marketing" in job_role:
        role_key = "digital marketer"

    elif "content" in job_role:
        role_key = "content writer"

    elif "designer" in job_role:
        role_key = "graphic designer"

    elif "video" in job_role:
        role_key = "video editor"

    elif "sales" in job_role:
        role_key = "sales executive"

    elif "customer" in job_role:
        role_key = "customer support"

    elif "frontend" in job_role:
        role_key = "frontend developer"

    elif "backend" in job_role:
        role_key = "backend developer"

    elif "full" in job_role:
        role_key = "full stack developer"

    elif "devops" in job_role:
        role_key = "devops engineer"

    elif "mobile" in job_role:
        role_key = "mobile developer"

    elif "ui" in job_role or "ux" in job_role:
        role_key = "ui/ux designer"

    else:
        role_key = "software engineer"

    required_skills = role_skills[role_key]

    # ================================
    # 🔍 SKILL MATCHING
    # ================================
    found_skills = [
        skill for skill in required_skills
        if re.search(rf"\b{re.escape(skill)}\b", text_lower)
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in found_skills
    ]

    # ================================
    # 📂 SECTION DETECTION
    # ================================
    sections = {
        "education": "education" in text_lower,
        "skills": "skills" in text_lower,
        "projects": "project" in text_lower,
        "experience": "experience" in text_lower,
        "certifications": "certification" in text_lower,
        "summary": "summary" in text_lower or "objective" in text_lower
    }

    sections_found = [k for k, v in sections.items() if v]
    sections_missing = [k for k, v in sections.items() if not v]

    # ================================
    # 📊 SCORE CALCULATION
    # ================================
    word_count = len(text.split())
    has_numbers = bool(re.search(r"\d+", text))
    numbers_count = len(re.findall(r"\d+", text))

    skill_score = round((len(found_skills) / len(required_skills)) * 50)
    section_score = min(len(sections_found) * 3, 20)
    impact_points = 10 if has_numbers else 0
    length_points = 10 if word_count > 100 else round((word_count / 100) * 10)
    keyword_points = 10 if len(found_skills) > 3 else round((len(found_skills) / 4) * 10)

    score = int(max(0, min(
        skill_score + section_score + impact_points +
        length_points + keyword_points,
        100
    )))

    score_breakdown = {
        "skills_match": {
            "score": skill_score,
            "max": 50,
            "label": "Skills Match"
        },

        "sections_complete": {
            "score": section_score,
            "max": 20,
            "label": "Sections Complete"
        },

        "measurable_impact": {
            "score": impact_points,
            "max": 10,
            "label": "Measurable Impact"
        },

        "resume_length": {
            "score": length_points,
            "max": 10,
            "label": "Resume Length"
        },

        "keyword_richness": {
            "score": keyword_points,
            "max": 10,
            "label": "Keyword Richness"
        },
    }

    # ================================
    # 💡 SUGGESTIONS
    # ================================
    suggestions = []

    if missing_skills:
        suggestions.append({
            "type": "skills",
            "priority": "high",
            "icon": "🔧",
            "message": f"Add missing skills: {', '.join(missing_skills)}",
            "impact": f"+{round((len(missing_skills) / len(required_skills)) * 50)} pts",
            "how": f"Add these to your Skills section: {', '.join(missing_skills)}"
        })

    for section in sections_missing:
        suggestions.append({
            "type": "section",
            "priority": "high",
            "icon": "📄",
            "message": f"Add a '{section.title()}' section",
            "impact": "+3 pts",
            "how": f"Create a '{section.title()}' section with relevant details"
        })

    if not has_numbers:
        suggestions.append({
            "type": "impact",
            "priority": "medium",
            "icon": "📈",
            "message": "Add measurable achievements with numbers",
            "impact": "+10 pts",
            "how": "Example: 'Improved query performance by 40%'"
        })

    elif numbers_count < 3:
        suggestions.append({
            "type": "impact",
            "priority": "medium",
            "icon": "📈",
            "message": "Add more quantifiable results",
            "impact": "Boosts credibility",
            "how": "Add percentages, metrics, KPIs, or performance improvements"
        })

    if word_count < 80:
        suggestions.append({
            "type": "length",
            "priority": "high",
            "icon": "📝",
            "message": "Resume is too short — expand your content",
            "impact": "+10 pts",
            "how": "Aim for 200–600 words"
        })

    elif word_count < 200:
        suggestions.append({
            "type": "length",
            "priority": "medium",
            "icon": "📝",
            "message": "Resume could be more detailed",
            "impact": "Improves readability",
            "how": "Expand project and experience descriptions"
        })

    if not sections["certifications"]:
        suggestions.append({
            "type": "certification",
            "priority": "low",
            "icon": "🎓",
            "message": f"Add relevant certifications for {role_key.title()}",
            "impact": "Boosts ATS score",
            "how": "Add role-relevant certifications"
        })

    if not sections["summary"]:
        suggestions.append({
            "type": "summary",
            "priority": "medium",
            "icon": "✍️",
            "message": "Add a professional summary",
            "impact": "+3 pts",
            "how": "Write 2-3 lines summarizing your profile"
        })

    # ================================
    # 💪 STRENGTHS
    # ================================
    strengths = []

    if found_skills:
        strengths.append(
            f"Strong skill match: {', '.join(found_skills)}"
        )

    if sections["projects"]:
        strengths.append("Includes project experience ✅")

    if sections["experience"]:
        strengths.append("Work experience present ✅")

    if has_numbers:
        strengths.append("Contains measurable achievements ✅")

    if sections["certifications"]:
        strengths.append("Certifications listed ✅")

    if word_count >= 200:
        strengths.append("Good resume length ✅")

    # ================================
    # ⚠️ WEAKNESSES
    # ================================
    weaknesses = []

    if missing_skills:
        weaknesses.append(
            f"Missing key skills: {', '.join(missing_skills)}"
        )

    if not sections["summary"]:
        weaknesses.append("No professional summary")

    if not has_numbers:
        weaknesses.append("No measurable impact or numbers")

    if word_count < 150:
        weaknesses.append(
            f"Resume is short ({word_count} words)"
        )

    if not sections["certifications"]:
        weaknesses.append("No certifications listed")

    # ================================
    # 🧠 EXPERIENCE LEVEL
    # ================================
    experience_level = "Fresher"

    if "intern" in text_lower:
        experience_level = "Internship Level"

    elif re.search(r"\b[2-9]\+?\s*years?\b", text_lower):
        experience_level = "Mid-Level (2+ years)"

    elif re.search(r"\b1\s*year\b", text_lower):
        experience_level = "Junior (1 year)"

    elif "experience" in text_lower:
        experience_level = "Experienced"

    # ================================
    # 🏷️ ATS CHECK
    # ================================
    ats_issues = []

    if not sections["skills"]:
        ats_issues.append(
            "No dedicated Skills section"
        )

    if len(found_skills) < 3:
        ats_issues.append(
            "Too few matching keywords for ATS"
        )

    if word_count < 100:
        ats_issues.append(
            "Resume too short for ATS parsing"
        )

    ats_score = max(
        0,
        100 - (len(ats_issues) * 25) - (len(missing_skills) * 5)
    )

    # ================================
    # 📦 EXTRA METRICS
    # ================================
    education_detected = any(
        word in text_lower for word in [
            "btech", "bachelor", "degree",
            "university", "college",
            "mca", "mba", "bca", "bsc"
        ]
    )

    projects_count = len(
        re.findall(r"\bproject\b", text_lower)
    )

    keyword_density = round(
        len(found_skills) / (word_count + 1),
        2
    )

    readability_score = min(
        100,
        int(word_count / 2)
    )

    impact_score = numbers_count

    preview = text[:1000]

    # ================================
    # 📦 FINAL OUTPUT
    # ================================
    return {
        "score": score,
        "job_role": role_key,

        "score_breakdown": score_breakdown,

        "matched_keywords": found_skills,
        "missing_keywords": missing_skills,

        "sections_found": sections_found,
        "sections_missing": sections_missing,

        "strengths": strengths,
        "weaknesses": weaknesses,

        "suggestions": suggestions,

        "ats_score": ats_score,
        "ats_issues": ats_issues,

        "experience_level": experience_level,
        "education_detected": education_detected,
        "projects_count": projects_count,
        "resume_length": word_count,
        "keyword_density": keyword_density,
        "readability_score": readability_score,
        "impact_score": impact_score,

        "preview": preview
    }


@app.post("/api/resume/analyze")
def analyze_api(request: ResumeRequest):
    return analyze_resume(
        request.resume_text,
        request.job_role
    )