import os
import uuid
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


# ============================================================
# 🔹 ENHANCE — AI-style bullet point rewriter
# ============================================================
def enhance(line):
    line = line.strip()
    if not line:
        return ""
    line = line.capitalize()

    keywords = {
        "web":        "Developed and deployed scalable web applications using modern frameworks",
        "react":      "Built dynamic, responsive user interfaces using React.js with component-based architecture",
        "python":     "Engineered backend logic and automation scripts using Python",
        "django":     "Developed RESTful APIs and web applications using Django framework",
        "flask":      "Built lightweight REST APIs and microservices using Flask",
        "sql":        "Designed and optimized complex SQL queries for data retrieval and reporting",
        "data":       "Analyzed large datasets to extract actionable business insights",
        "machine":    "Implemented machine learning models for predictive analytics",
        "docker":     "Containerized applications using Docker for consistent deployment",
        "api":        "Integrated third-party REST APIs to extend application functionality",
        "node":       "Built scalable server-side applications using Node.js",
        "javascript": "Developed interactive frontend features using modern JavaScript (ES6+)",
        "css":        "Designed responsive, mobile-first UI layouts using CSS3 and Flexbox/Grid",
        "git":        "Managed source control and team collaboration using Git and GitHub",
        "aws":        "Deployed and managed cloud infrastructure on Amazon Web Services",
        "project":    f"Designed, developed, and delivered {line} from concept to completion",
        "intern":     f"Contributed to {line} as part of a professional internship experience",
        "test":       "Wrote unit and integration tests to ensure code quality and reliability",
        "database":   "Designed normalized database schemas and managed data migrations",
    }

    line_lower = line.lower()
    for key, enhanced in keywords.items():
        if key in line_lower:
            return enhanced

    # Generic strong action verb fallback
    return f"Spearheaded {line.lower()} with focus on performance and scalability"


# ============================================================
# 🔹 SUMMARY GENERATOR — role-aware professional summary
# ============================================================
def generate_summary(job_role, name):
    role = job_role.lower() if job_role else ""

    summaries = {
        "data analyst":        f"Results-driven Data Analyst with hands-on experience in SQL, Python, and data visualization tools. Skilled at transforming complex datasets into clear, actionable business insights.",
        "data scientist":      f"Analytical Data Scientist with expertise in machine learning, statistical modeling, and Python. Passionate about building predictive models that drive data-informed decisions.",
        "software engineer":   f"Results-driven Software Engineer with strong problem-solving skills and experience building scalable, high-performance applications across the full software development lifecycle.",
        "frontend developer":  f"Creative Frontend Developer skilled in React.js, HTML5, and CSS3. Focused on building responsive, accessible, and visually engaging user interfaces.",
        "backend developer":   f"Backend Developer experienced in building robust REST APIs and server-side systems. Proficient in Python, Node.js, and database design.",
        "full stack developer": f"Full Stack Developer with end-to-end experience in both frontend and backend technologies. Comfortable working across the entire stack to deliver complete, production-ready applications.",
        "devops engineer":     f"DevOps Engineer experienced in CI/CD pipelines, containerization with Docker, and cloud infrastructure management on AWS.",
        "mobile developer":    f"Mobile Developer with experience building cross-platform applications using Flutter and React Native. Focused on smooth UX and performance.",
        "ui/ux designer":      f"Creative UI/UX Designer with a strong eye for detail and user-centered design thinking. Proficient in Figma and Adobe XD.",
    }

    for key, summary in summaries.items():
        if key in role:
            return summary

    return f"Results-driven professional with strong problem-solving skills and experience in building scalable, impactful solutions."


# ============================================================
# 🔹 RESUME TEXT PARSER
# ============================================================
def rewrite_resume(text, job_role=""):
    print("🔥 SMART GENERATOR RUNNING")

    lines = text.split("\n")
    skills = []
    experience = []
    projects = []
    education = []
    current_section = None

    for line in lines:
        l = line.strip()
        if not l:
            continue
        l_lower = l.lower()

        if l_lower.startswith("skills"):
            current_section = "skills"
        elif l_lower.startswith("experience"):
            current_section = "experience"
        elif l_lower.startswith("projects"):
            current_section = "projects"
        elif l_lower.startswith("education"):
            current_section = "education"
        elif any(l_lower.startswith(x) for x in ["name", "email", "role"]):
            current_section = None
        else:
            if current_section == "skills":
                skills.append(l)
            elif current_section == "experience":
                experience.append(l)
            elif current_section == "projects":
                projects.append(l)
            elif current_section == "education":
                education.append(l)

    return skills, experience, projects, education


# ============================================================
# 🔹 DOCX HELPERS
# ============================================================
def add_horizontal_line(paragraph, color="4F46E5"):
    """Add a colored bottom border to a paragraph (acts as a divider line)."""
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), color)
    pBdr.append(bottom)
    pPr.append(pBdr)


def set_cell_bg(cell, hex_color):
    """Set background color of a table cell."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)


def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def set_doc_margins(doc, top=1.0, bottom=1.0, left=1.0, right=1.0):
    section = doc.sections[0]
    section.top_margin    = Inches(top)
    section.bottom_margin = Inches(bottom)
    section.left_margin   = Inches(left)
    section.right_margin  = Inches(right)


# ============================================================
# 🔹 TEMPLATE 1 — CLASSIC (ATS-Friendly, Clean Black & White)
# ============================================================
def generate_classic(name, email, phone, job_role, linkedin, github,
                     skills, experience, projects, education, summary_text):

    doc = Document()
    set_doc_margins(doc, top=0.8, bottom=0.8, left=1.0, right=1.0)

    # --- NAME ---
    title = doc.add_paragraph()
    run = title.add_run(name.upper())
    run.bold = True
    run.font.size = Pt(24)
    run.font.color.rgb = RGBColor(0, 0, 0)
    run.font.name = 'Georgia'
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(2)

    # --- ROLE ---
    role_p = doc.add_paragraph()
    role_run = role_p.add_run(job_role or "Software Professional")
    role_run.font.size = Pt(11)
    role_run.font.color.rgb = RGBColor(80, 80, 80)
    role_run.font.name = 'Calibri'
    role_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    role_p.paragraph_format.space_after = Pt(4)

    # --- CONTACT ---
    contact_parts = []
    if email:   contact_parts.append(f"✉ {email}")
    if phone:   contact_parts.append(f"☎ {phone}")
    if linkedin: contact_parts.append(f"🔗 {linkedin}")
    if github:  contact_parts.append(f"⌨ {github}")

    if contact_parts:
        contact_p = doc.add_paragraph()
        contact_run = contact_p.add_run("  |  ".join(contact_parts))
        contact_run.font.size = Pt(9)
        contact_run.font.color.rgb = RGBColor(80, 80, 80)
        contact_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        contact_p.paragraph_format.space_after = Pt(8)

    def add_section_header(title_text):
        p = doc.add_paragraph()
        run = p.add_run(title_text)
        run.bold = True
        run.font.size = Pt(12)
        run.font.name = 'Georgia'
        run.font.color.rgb = RGBColor(0, 0, 0)
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(2)
        add_horizontal_line(p, "000000")
        return p

    def add_bullet(text, size=10):
        p = doc.add_paragraph(style='List Bullet')
        run = p.add_run(text)
        run.font.size = Pt(size)
        run.font.name = 'Calibri'
        p.paragraph_format.space_after = Pt(2)

    # SUMMARY
    add_section_header("PROFESSIONAL SUMMARY")
    sp = doc.add_paragraph(summary_text)
    sp.runs[0].font.size = Pt(10)
    sp.runs[0].font.name = 'Calibri'
    sp.paragraph_format.space_after = Pt(4)

    # SKILLS
    if skills:
        add_section_header("SKILLS")
        unique = sorted(set(
            skill.strip().title()
            for s in skills
            for skill in s.split(",")
            if skill.strip()
        ))
        # Skills as comma-separated line (ATS-friendly)
        p = doc.add_paragraph()
        run = p.add_run(" • ".join(unique))
        run.font.size = Pt(10)
        run.font.name = 'Calibri'

    # EXPERIENCE
    if experience:
        add_section_header("EXPERIENCE")
        for e in experience:
            if e.strip():
                add_bullet(enhance(e.strip()))

    # PROJECTS
    if projects:
        add_section_header("PROJECTS")
        for p_item in projects:
            if p_item.strip():
                add_bullet(enhance(p_item.strip()))

    # EDUCATION
    if education:
        add_section_header("EDUCATION")
        for e in education:
            if e.strip():
                add_bullet(e.strip().capitalize())

    return doc


# ============================================================
# 🔹 TEMPLATE 2 — MODERN (Two-column with colored sidebar)
# ============================================================
def generate_modern(name, email, phone, job_role, linkedin, github,
                    skills, experience, projects, education, summary_text):

    doc = Document()
    set_doc_margins(doc, top=0.6, bottom=0.6, left=0.5, right=0.5)

    ACCENT   = "4F46E5"   # Indigo
    SIDEBAR  = "1E1B4B"   # Dark navy
    WHITE    = "FFFFFF"
    LIGHT    = "F1F5F9"

    accent_rgb = RGBColor(*hex_to_rgb(ACCENT))
    white_rgb  = RGBColor(255, 255, 255)

    # ── HEADER BANNER (full-width table) ──
    header_table = doc.add_table(rows=1, cols=1)
    header_table.style = 'Table Grid'
    hcell = header_table.cell(0, 0)
    set_cell_bg(hcell, SIDEBAR)

    # Name
    name_p = hcell.paragraphs[0]
    name_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    nr = name_p.add_run(name)
    nr.bold = True
    nr.font.size = Pt(26)
    nr.font.color.rgb = white_rgb
    nr.font.name = 'Calibri'

    # Role under name
    role_p = hcell.add_paragraph()
    rr = role_p.add_run(job_role or "Software Professional")
    rr.font.size = Pt(12)
    rr.font.color.rgb = RGBColor(*hex_to_rgb("818CF8"))
    rr.font.name = 'Calibri'

    # Contact row
    contact_parts = []
    if email:    contact_parts.append(f"✉ {email}")
    if phone:    contact_parts.append(f"☎ {phone}")
    if linkedin: contact_parts.append(f"🔗 {linkedin}")
    if github:   contact_parts.append(f"⌨ {github}")

    if contact_parts:
        cp = hcell.add_paragraph()
        cr = cp.add_run("   ".join(contact_parts))
        cr.font.size = Pt(9)
        cr.font.color.rgb = RGBColor(*hex_to_rgb("94A3B8"))

    hcell.paragraphs[0].paragraph_format.space_before = Pt(8)
    for para in hcell.paragraphs:
        para.paragraph_format.left_indent = Inches(0.2)
        para.paragraph_format.space_after = Pt(3)

    # Last paragraph bottom padding
    hcell.paragraphs[-1].paragraph_format.space_after = Pt(8)

    doc.add_paragraph("")

    # ── TWO-COLUMN BODY ──
    body_table = doc.add_table(rows=1, cols=2)
    body_table.style = 'Table Grid'
    body_table.columns[0].width = Inches(2.2)
    body_table.columns[1].width = Inches(4.8)

    left_cell  = body_table.cell(0, 0)
    right_cell = body_table.cell(0, 1)

    set_cell_bg(left_cell, LIGHT)

    def left_section(title_text):
        p = left_cell.add_paragraph()
        r = p.add_run(title_text.upper())
        r.bold = True
        r.font.size = Pt(9)
        r.font.color.rgb = accent_rgb
        r.font.name = 'Calibri'
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.left_indent = Inches(0.1)
        add_horizontal_line(p, ACCENT)

    def left_item(text, size=9):
        p = left_cell.add_paragraph()
        r = p.add_run(text)
        r.font.size = Pt(size)
        r.font.name = 'Calibri'
        r.font.color.rgb = RGBColor(30, 30, 30)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.left_indent = Inches(0.1)

    def right_section(title_text):
        p = right_cell.add_paragraph()
        r = p.add_run(title_text.upper())
        r.bold = True
        r.font.size = Pt(10)
        r.font.color.rgb = accent_rgb
        r.font.name = 'Calibri'
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.left_indent = Inches(0.15)
        add_horizontal_line(p, ACCENT)

    def right_bullet(text, size=10):
        p = right_cell.add_paragraph()
        r = p.add_run(f"▸  {text}")
        r.font.size = Pt(size)
        r.font.name = 'Calibri'
        r.font.color.rgb = RGBColor(30, 30, 30)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.left_indent = Inches(0.15)

    # ── LEFT COLUMN: Skills ──
    if skills:
        left_section("Skills")
        unique = sorted(set(
            skill.strip().title()
            for s in skills
            for skill in s.split(",")
            if skill.strip()
        ))
        for skill in unique:
            left_item(f"• {skill}")

    # ── LEFT COLUMN: Education ──
    if education:
        left_section("Education")
        for e in education:
            if e.strip():
                left_item(e.strip().capitalize())

    # ── LEFT COLUMN: Contact repeat (for print) ──
    left_section("Contact")
    if email:    left_item(f"✉ {email}", 8)
    if phone:    left_item(f"☎ {phone}", 8)
    if linkedin: left_item(f"🔗 {linkedin}", 8)
    if github:   left_item(f"⌨ {github}", 8)

    # Add padding to left cell
    left_cell.paragraphs[-1].paragraph_format.space_after = Pt(20)

    # ── RIGHT COLUMN: Summary ──
    right_section("Professional Summary")
    sp = right_cell.add_paragraph()
    sr = sp.add_run(summary_text)
    sr.font.size = Pt(10)
    sr.font.name = 'Calibri'
    sp.paragraph_format.left_indent = Inches(0.15)
    sp.paragraph_format.space_after = Pt(6)

    # ── RIGHT COLUMN: Experience ──
    if experience:
        right_section("Experience")
        for e in experience:
            if e.strip():
                right_bullet(enhance(e.strip()))

    # ── RIGHT COLUMN: Projects ──
    if projects:
        right_section("Projects")
        for p_item in projects:
            if p_item.strip():
                right_bullet(enhance(p_item.strip()))

    right_cell.paragraphs[-1].paragraph_format.space_after = Pt(20)

    return doc


# ============================================================
# 🔹 TEMPLATE 3 — MINIMAL (Typography-focused, elegant)
# ============================================================
def generate_minimal(name, email, phone, job_role, linkedin, github,
                     skills, experience, projects, education, summary_text):

    doc = Document()
    set_doc_margins(doc, top=1.0, bottom=1.0, left=1.2, right=1.2)

    ACCENT = "6366F1"
    accent_rgb = RGBColor(*hex_to_rgb(ACCENT))

    # ── NAME ──
    name_p = doc.add_paragraph()
    nr = name_p.add_run(name)
    nr.bold = True
    nr.font.size = Pt(28)
    nr.font.name = 'Georgia'
    nr.font.color.rgb = RGBColor(15, 15, 15)
    name_p.paragraph_format.space_after = Pt(0)

    # ── ROLE ──
    role_p = doc.add_paragraph()
    rr = role_p.add_run(job_role or "Software Professional")
    rr.font.size = Pt(12)
    rr.font.name = 'Calibri'
    rr.font.color.rgb = accent_rgb
    rr.bold = False
    role_p.paragraph_format.space_after = Pt(6)

    # ── CONTACT LINE ──
    contact_parts = []
    if email:    contact_parts.append(email)
    if phone:    contact_parts.append(phone)
    if linkedin: contact_parts.append(linkedin)
    if github:   contact_parts.append(github)

    if contact_parts:
        cp = doc.add_paragraph()
        cr = cp.add_run("  ·  ".join(contact_parts))
        cr.font.size = Pt(9)
        cr.font.name = 'Calibri'
        cr.font.color.rgb = RGBColor(120, 120, 120)
        cp.paragraph_format.space_after = Pt(14)

    # ── FULL DIVIDER ──
    div_p = doc.add_paragraph()
    add_horizontal_line(div_p, ACCENT)
    div_p.paragraph_format.space_after = Pt(10)

    def add_section(title_text):
        p = doc.add_paragraph()
        r = p.add_run(title_text)
        r.bold = True
        r.font.size = Pt(10)
        r.font.name = 'Calibri'
        r.font.color.rgb = accent_rgb
        r.font.all_caps = True
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        add_horizontal_line(p, "E2E8F0")

    def add_body(text, size=10):
        p = doc.add_paragraph()
        r = p.add_run(text)
        r.font.size = Pt(size)
        r.font.name = 'Calibri'
        r.font.color.rgb = RGBColor(40, 40, 40)
        p.paragraph_format.space_after = Pt(3)
        return p

    def add_min_bullet(text):
        p = doc.add_paragraph()
        r = p.add_run(f"—  {text}")
        r.font.size = Pt(10)
        r.font.name = 'Calibri'
        r.font.color.rgb = RGBColor(40, 40, 40)
        p.paragraph_format.left_indent = Inches(0.15)
        p.paragraph_format.space_after = Pt(4)

    # SUMMARY
    add_section("Summary")
    add_body(summary_text)

    # SKILLS
    if skills:
        add_section("Skills")
        unique = sorted(set(
            skill.strip().title()
            for s in skills
            for skill in s.split(",")
            if skill.strip()
        ))
        skills_p = doc.add_paragraph()
        sr = skills_p.add_run("  ·  ".join(unique))
        sr.font.size = Pt(10)
        sr.font.name = 'Calibri'
        sr.font.color.rgb = RGBColor(60, 60, 60)

    # EXPERIENCE
    if experience:
        add_section("Experience")
        for e in experience:
            if e.strip():
                add_min_bullet(enhance(e.strip()))

    # PROJECTS
    if projects:
        add_section("Projects")
        for p_item in projects:
            if p_item.strip():
                add_min_bullet(enhance(p_item.strip()))

    # EDUCATION
    if education:
        add_section("Education")
        for e in education:
            if e.strip():
                add_min_bullet(e.strip().capitalize())

    return doc


# ============================================================
# 🔹 MAIN ENTRY POINT
# ============================================================
def generate_resume(
    text,
    name="YOUR NAME",
    email="",
    phone="",
    job_role="",
    linkedin="",
    github="",
    template="classic",   # "classic" | "modern" | "minimal"
    suggestions=None
):
    os.makedirs("generated", exist_ok=True)

    # Parse sections from raw text
    skills, experience, projects, education = rewrite_resume(text, job_role)

    # Generate role-aware summary
    summary_text = generate_summary(job_role, name)

    # Pick template
    if template == "modern":
        doc = generate_modern(name, email, phone, job_role, linkedin, github,
                              skills, experience, projects, education, summary_text)
    elif template == "minimal":
        doc = generate_minimal(name, email, phone, job_role, linkedin, github,
                               skills, experience, projects, education, summary_text)
    else:
        doc = generate_classic(name, email, phone, job_role, linkedin, github,
                               skills, experience, projects, education, summary_text)

    # Save file
    filename = f"generated/{uuid.uuid4()}.docx"
    doc.save(filename)
    print(f"✅ Resume generated: {filename} | Template: {template}")

    return filename