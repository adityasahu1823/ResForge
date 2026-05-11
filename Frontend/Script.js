// ================= API =================
const API = "http://127.0.0.1:8000/api/resume";

console.log("✅ SCRIPT LOADED");

// ================= AUTH CHECK =================
const user = JSON.parse(localStorage.getItem("user"));

if (window.location.pathname.includes("analyze.html")) {
  if (!user) {
    alert("Please login first");
    window.location.href = "login.html";
  }
}

// ================= LOGIN =================
const loginForm = document.getElementById("loginForm");

if (loginForm) {
  loginForm.addEventListener("submit", async (e) => {
    e.preventDefault();

    const email = document.getElementById("loginEmail").value;
    const password = document.getElementById("loginPassword").value;

    try {

      const res = await fetch("http://127.0.0.1:5000/api/login", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ email, password })
      });

      const data = await res.json();

      if (res.ok) {

        localStorage.setItem(
          "user",
          JSON.stringify(data.user || { email })
        );

        alert("✅ Login successful");

        window.location.href = "home.html";

      } else {

        alert(data.message || "❌ Invalid credentials");
      }

    } catch (err) {

      console.error(err);

      alert("❌ Server error. Is backend running?");
    }
  });
}

// ================= SIGNUP =================
const signupForm = document.getElementById("signupForm");

if (signupForm) {
  signupForm.addEventListener("submit", async (e) => {
    e.preventDefault();

    const name =
      document.getElementById("signupName")?.value || "";

    const email =
      document.getElementById("signupEmail").value;

    const password =
      document.getElementById("signupPassword").value;

    try {

      const res = await fetch("http://127.0.0.1:5000/api/signup", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          name,
          email,
          password
        })
      });

      const data = await res.json();

      if (res.ok) {

        alert("✅ Account created! Please login.");

        window.location.href = "login.html";

      } else {

        alert(data.message || "❌ Signup failed");
      }

    } catch (err) {

      console.error(err);

      alert("❌ Server error");
    }
  });
}

// ================= NAVBAR USER =================
const userEmail = document.getElementById("userEmail");
const logoutBtn = document.getElementById("logoutBtn");
const loginLink = document.getElementById("loginLink");
const signupLink = document.getElementById("signupLink");

if (user) {

  if (userEmail) {
    userEmail.innerText = user.email;
  }

  if (logoutBtn) {

    logoutBtn.style.display = "inline-block";

    logoutBtn.onclick = () => {

      localStorage.removeItem("user");

      window.location.href = "login.html";
    };
  }

  if (loginLink) loginLink.style.display = "none";
  if (signupLink) signupLink.style.display = "none";

} else {

  if (logoutBtn) logoutBtn.style.display = "none";

  if (loginLink) loginLink.style.display = "inline-block";
  if (signupLink) signupLink.style.display = "inline-block";
}

// ================= FILE UPLOAD =================
const dropZone = document.getElementById("dropZone");
const fileInput = document.getElementById("fileInput");
const fileStatus = document.getElementById("fileStatus");

if (dropZone && fileInput) {

  dropZone.onclick = () => fileInput.click();

  dropZone.ondragover = (e) => {
    e.preventDefault();
    dropZone.style.background = "rgba(255,255,255,0.05)";
  };

  dropZone.ondragleave = () => {
    dropZone.style.background = "transparent";
  };

  dropZone.ondrop = (e) => {

    e.preventDefault();

    fileInput.files = e.dataTransfer.files;

    const file = fileInput.files[0];

    if (file && fileStatus) {

      const sizeKB = (file.size / 1024).toFixed(1);

      fileStatus.innerHTML =
        `✅ Uploaded: <strong>${file.name}</strong> (${sizeKB} KB)`;

      dropZone.style.border = "2px solid #22c55e";
      dropZone.style.color = "#22c55e";
    }

    dropZone.style.background = "transparent";
  };
}

if (fileInput) {

  fileInput.addEventListener("change", () => {

    const file = fileInput.files[0];

    if (file && fileStatus) {

      fileStatus.innerHTML =
        `✅ Uploaded: <strong>${file.name}</strong>`;
    }
  });
}

// ================= ANALYZE FORM =================
const form = document.getElementById("analyzeForm");

if (form) {

  form.addEventListener("submit", async (e) => {

    e.preventDefault();

    const role = document.getElementById("role").value;

    const file = fileInput?.files[0];

    if (!file) {

      alert("Please upload a resume file");

      return;
    }

    try {

      showLoading();

      const formData = new FormData();

      formData.append("file", file);
      formData.append("job_role", role);

      const res = await fetch(`${API}/upload`, {
        method: "POST",
        body: formData
      });

      const result = await res.json();

      if (!res.ok) {
        throw new Error(result.detail || "Upload failed");
      }

      console.log("🔥 BACKEND RESPONSE:", result);

      const data = result.analysis || result;

      displayResults(data);

    } catch (err) {

      console.error(err);

      showError(err.message);
    }
  });
}

// ================= DISPLAY RESULTS =================
function displayResults(data) {

  console.log("📊 Analysis Data:", data);

  const emptyState = document.getElementById("emptyState");
  const results = document.getElementById("results");

  // Hide empty dashboard
  if (emptyState) {
    emptyState.classList.add("hidden");
  }

  // Show results
  if (results) {
    results.classList.add("show");
  }

  // KPI CARDS
  const scoreEl = document.getElementById("score");
  const atsScoreEl = document.getElementById("atsScore");
  const experienceEl = document.getElementById("experience");
  const wordCountEl = document.getElementById("wordCount");

  if (scoreEl) scoreEl.innerText = data.score ?? 0;

  if (atsScoreEl)
    atsScoreEl.innerText =
      data.ats_score !== undefined
        ? `${data.ats_score}`
        : "N/A";

  if (experienceEl)
    experienceEl.innerText =
      data.experience_level || "N/A";

  if (wordCountEl)
    wordCountEl.innerText =
      data.resume_length || 0;

  // SCORE BREAKDOWN
  const breakdown = document.getElementById("scoreBreakdown");

  if (breakdown && data.score_breakdown) {

    breakdown.innerHTML = "";

    Object.values(data.score_breakdown).forEach(item => {

      const percent =
        Math.round((item.score / item.max) * 100);

      breakdown.innerHTML += `
        <div class="breakdown-item">
          <div class="breakdown-meta">
            <strong>${item.label}</strong>
            <span>${item.score}/${item.max}</span>
          </div>

          <div class="bar-track">
            <div class="bar-fill"
                 style="width:${percent}%">
            </div>
          </div>
        </div>
      `;
    });
  }

  // MATCHED SKILLS
  const matched =
    document.getElementById("matchedSkills");

  const matchedData =
    data.matched_skills ||
    data.matched_keywords ||
    [];

  if (matched) {

    matched.innerHTML = "";

    matchedData.forEach(skill => {
      matched.innerHTML += `<li>✅ ${skill}</li>`;
    });
  }

  const matchedCount =
    document.getElementById("matchedCount");

  if (matchedCount)
    matchedCount.innerText = matchedData.length;

  // MISSING SKILLS
  const missing =
    document.getElementById("missingSkills");

  const missingData =
    data.missing_skills ||
    data.missing_keywords ||
    [];

  if (missing) {

    missing.innerHTML = "";

    missingData.forEach(skill => {
      missing.innerHTML += `<li>❌ ${skill}</li>`;
    });
  }

  const missingCount =
    document.getElementById("missingCount");

  if (missingCount)
    missingCount.innerText = missingData.length;

  // STRENGTHS
  const strengths =
    document.getElementById("strengths");

  if (strengths) {

    strengths.innerHTML = "";

    (data.strengths || []).forEach(s => {
      strengths.innerHTML += `<li>${s}</li>`;
    });
  }

  // WEAKNESSES
  const weaknesses =
    document.getElementById("weaknesses");

  if (weaknesses) {

    weaknesses.innerHTML = "";

    (data.weaknesses || []).forEach(w => {
      weaknesses.innerHTML += `<li>${w}</li>`;
    });
  }

  // ATS ISSUES
  const atsIssues =
    document.getElementById("atsIssues");

  const atsIssuesRow =
    document.getElementById("atsIssuesRow");

  const issues =
      data.ats_issues
   || data.atsIssues
   || [];

  if (atsIssues && atsIssuesRow) {

    atsIssues.innerHTML = "";

    if (issues.length > 0) {

      issues.forEach(issue => {
        atsIssues.innerHTML += `
          <li>⚠️ ${issue}</li>
        `;
      });

      atsIssuesRow.style.display = "grid";

    } else {

      atsIssuesRow.style.display = "none";
    }
  }

  // SUGGESTIONS
  const suggestions =
    document.getElementById("suggestions");

  const suggestionsData =
    data.suggestions || [];

  if (suggestions) {

    suggestions.innerHTML = "";

    suggestionsData.forEach(s => {

      if (typeof s === "string") {

        suggestions.innerHTML += `
          <div class="suggestion-item">
            <div class="suggestion-title">
              💡 ${s}
            </div>
          </div>
        `;

      } else {

        suggestions.innerHTML += `
          <div class="suggestion-item">

            <div class="suggestion-title">
              ${s.icon || "💡"} ${s.message}
            </div>

            <div class="suggestion-impact">
              ${s.impact || ""}
            </div>

            <div class="suggestion-how">
              👉 ${s.how || ""}
            </div>

          </div>
        `;
      }
    });
  }

  const suggestionsCount =
    document.getElementById("suggestionsCount");

  if (suggestionsCount)
    suggestionsCount.innerText =
      suggestionsData.length;
}

// ================= LOADING =================
function showLoading() {

  const emptyState =
    document.getElementById("emptyState");

  const results =
    document.getElementById("results");

  if (!results) return;

  if (emptyState) {
    emptyState.classList.add("hidden");
  }

  results.classList.add("show");

  const scoreEl =
    document.getElementById("score");

  const atsScoreEl =
    document.getElementById("atsScore");

  const experienceEl =
    document.getElementById("experience");

  const wordCountEl =
    document.getElementById("wordCount");

  if (scoreEl) scoreEl.innerText = "…";

  if (atsScoreEl) atsScoreEl.innerText = "…";

  if (experienceEl)
    experienceEl.innerText = "Analyzing…";

  if (wordCountEl)
    wordCountEl.innerText = "…";
}

// ================= ERROR =================
function showError(message) {

  console.error("❌ ERROR:", message);

  const emptyState =
    document.getElementById("emptyState");

  const results =
    document.getElementById("results");

  if (!results) return;

  if (emptyState) {
    emptyState.classList.add("hidden");
  }

  results.classList.add("show");

  const suggestions =
    document.getElementById("suggestions");

  if (suggestions) {

    suggestions.innerHTML = `
      <div class="suggestion-item">
        <div class="suggestion-title">
          ❌ ${message}
        </div>
      </div>
    `;
  }
}

// ================= BUILD RESUME =================
const buildForm = document.getElementById("buildForm");

if (buildForm) {

  buildForm.addEventListener("submit", async (e) => {

    e.preventDefault();

    const resultDiv =
      document.getElementById("result");

    if (resultDiv) {
      resultDiv.innerHTML =
        "⏳ Generating resume...";
    }

    const name =
      document.getElementById("name")?.value || "";

    const email =
      document.getElementById("email")?.value || "";

    const role =
      document.getElementById("role")?.value || "";

    const phone =
      document.getElementById("phone")?.value || "";

    const linkedin =
      document.getElementById("linkedin")?.value || "";

    const github =
      document.getElementById("github")?.value || "";

    const templateInput =
      document.querySelector(
        'input[name="template"]:checked'
      );

    const template =
      templateInput
        ? templateInput.value
        : "classic";

    const resumeText = `
Name: ${name}
Email: ${email}
Role: ${role}

Skills:
${document.getElementById("skills")?.value || ""}

Education:
${document.getElementById("education")?.value || ""}

Experience:
${document.getElementById("experience")?.value || ""}

Projects:
${document.getElementById("projects")?.value || ""}
`;

    const data = {
      name,
      email,
      phone,
      linkedin,
      github,
      template,
      job_role: role,
      resume_text: resumeText
    };

    try {

      const res = await fetch(
        "http://127.0.0.1:8000/api/resume/generate",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify(data)
        }
      );

      if (!res.ok) {

        const errText = await res.text();

        if (resultDiv) {
          resultDiv.innerHTML =
            `❌ Error: ${errText}`;
        }

        return;
      }

      // Download DOCX
      const blob = await res.blob();

      const url =
        window.URL.createObjectURL(blob);

      const a =
        document.createElement("a");

      a.href = url;

      a.download =
        `${name.replace(/\s+/g, "_") || "Resume"}_Resume.docx`;

      document.body.appendChild(a);

      a.click();

      a.remove();

      window.URL.revokeObjectURL(url);

      if (resultDiv) {

        resultDiv.innerHTML =
          `✅ Resume generated successfully!`;
      }

    } catch (err) {

      console.error(err);

      if (resultDiv) {

        resultDiv.innerHTML =
          `❌ Could not connect to server`;
      }
    }
  });
}