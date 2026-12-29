ALADDIN AI — INTEGRATED WORKSPACE + BACKEND PACKAGE
Version 3.1.0

WHAT IS INCLUDED
- index.html: full Aladdin AI frontend/workspace.
- manifest.webmanifest, sw.js, offline.html, icons/: PWA and offline shell.
- backend/: FastAPI backend, AI chat, code generation, code review, admin/security APIs.
- render.yaml: Render Blueprint configuration.
- .nojekyll: prevents GitHub Pages/Jekyll from skipping underscore-prefixed assets.

IMPORTANT PROJECT LAYOUT
Upload the CONTENTS of this package into the ROOT of the existing GitHub repository.
The final repository layout must look like this:
  /index.html
  /manifest.webmanifest
  /sw.js
  /offline.html
  /render.yaml
  /icons/...
  /backend/app.py
  /backend/ai_engine.py
  /backend/code_generator.py
  /backend/debugger.py
  /backend/requirements.txt
  /backend/generate_admin_hash.py
  /backend/.env.example
  /backend/tests/test_admin_security.py
Do NOT upload the outer Aladdin_AI_Integrated_Upgrade folder as an extra folder level.
Do NOT rename ai_engine.py or requirements.txt.

PART A — BACK UP BEFORE REPLACING FILES
1. Open https://github.com/rehsaant28-afk/MH.com on GitHub.
2. Open the main branch and use Code > Download ZIP to save a backup.
3. Keep the backup on your phone/computer. Do not delete the repository.

PART B — REPLACE OLD FILES IN THE SAME REPOSITORY
1. In the repository main page, remove old conflicting root files only after the backup.
   Typical old files to remove/replace include old index.html, app.py, ai-engine.py,
   code_generator.py, debugger.py, requirement.txt, old render.yaml, old service worker,
   and old manifest/offline files. Keep unrelated assets only if you know they are needed.
2. GitHub web interface: open a file, tap the trash/delete icon, add a commit message,
   then commit to main. Repeat for each conflicting file. GitHub web does not provide a
   safe one-tap bulk delete for this task.
3. Extract this ZIP on your device. Open the extracted Aladdin_AI_Integrated_Upgrade folder.
4. Upload the package CONTENTS to the repository root. On GitHub use Add file > Upload files.
   Upload root files first, then upload the backend folder contents while preserving the
   backend/ and backend/tests/ paths. Upload icons/ while preserving its folder path.
5. Commit the upload to the main branch. Confirm index.html is visible at repository root,
   and backend/app.py is inside backend (not at repository root).

PART C — GITHUB PAGES (FRONTEND)
1. Repository > Settings > Pages.
2. Under Build and deployment choose Deploy from a branch.
3. Branch: main; folder: /(root). Save.
4. The website should remain at https://rehsaant28-afk.github.io/MH.com/ .
5. Wait for the Pages deployment to finish. Open the URL and do a hard refresh/clear site
   data if the old cached version still appears. The new service-worker cache is v4.

PART D — KEEP THE EXISTING RENDER SERVICE (BACKEND)
Do NOT create a second Render service and do NOT delete the existing service. In the
existing service settings, confirm these values:
- Root Directory: backend
- Build Command: pip install -r requirements.txt
- Start Command: uvicorn app:app --host 0.0.0.0 --port $PORT
- Health Check Path: /health
- Auto-Deploy: enabled (if you want GitHub commits to redeploy automatically).
The backend files are in backend/, so Root Directory must be backend.
If the existing Render service is already connected to this repository and branch main,
keep that connection. A GitHub commit can trigger redeployment when Auto-Deploy is enabled.
If it is connected to a different branch, select main.

RENDER ENVIRONMENT VARIABLES
Required for AI chat/code tools:
- AI_API_KEY = your provider API key (Render only; never put it in GitHub/frontend).
- AI_MODEL = gpt-4o-mini (or a model supported by your provider).
- ALLOWED_ORIGINS = https://rehsaant28-afk.github.io
Optional provider setting:
- AI_BASE_URL = leave unset/blank for the default OpenAI endpoint; set only if your provider
  supplies an OpenAI-compatible endpoint.
Admin security (needed to use the owner/admin portal):
- ADMIN_USERNAME = admin (or your chosen username).
- ADMIN_PASSWORD_HASH = generate with backend/generate_admin_hash.py; store the printed hash
  in Render only. Do not put a real password or hash in GitHub.
- ADMIN_SESSION_SECRET = a unique random secret with at least 32 random bytes.
Email approval (needed for the two-step admin approval flow):
- ADMIN_ALERT_EMAIL = inbox that receives approval requests.
- SMTP_HOST = smtp.gmail.com (if using Gmail).
- SMTP_PORT = 587
- SMTP_USERNAME = sender Gmail address.
- SMTP_PASSWORD = Gmail App Password, not the normal Gmail password.
- SMTP_FROM = sender address.
Other values:
- BACKEND_PUBLIC_URL = https://aladdin-ai-backend.onrender.com
- DATABASE_PATH = /var/data/aladdin.sqlite3

PERSISTENT DATABASE NOTE
The Render Blueprint declares a 1 GB persistent disk mounted at /var/data. A persistent disk
requires a paid Render service plan. If the existing service is on a free plan and has no disk,
SQLite data may be lost on restart/redeploy. Do not change to a paid plan without reviewing
Render's current pricing. If a disk is already attached, verify its mount path is /var/data.

PART E — VERIFY THE BACKEND BEFORE TESTING CHAT
Open these URLs in a browser:
- https://aladdin-ai-backend.onrender.com/
- https://aladdin-ai-backend.onrender.com/health
- https://aladdin-ai-backend.onrender.com/docs
Expected: root reports status running; /health reports status ok and database connected;
/docs shows the FastAPI API page. AI configured should be true after AI_API_KEY is saved.
Then open the GitHub Pages website, enter Aladdin AI, open Settings/AI connection and
confirm the endpoint is https://aladdin-ai-backend.onrender.com/api/chat. Test connection.
If chat says backend unavailable, check Render logs and ALLOWED_ORIGINS first.

KNOWN REAL LIMITATIONS
- A successful /health response proves service/database health, not that the AI provider or
  SMTP can complete a real request. Test those separately.
- Image/video generation, full Android virtualization, cloud file storage, billing, and a
  public user-account system are not fully implemented by this package. Related UI panels
  are setup points, local tools, or simulations and must not be treated as live services.
- Admin email approval requires correctly configured SMTP. If SMTP is not configured, admin
  access requests will return a clear 503 error.
- The browser-based AladdinOS panel is a simulator, not a real Android operating system.

LOCAL CHECKS (optional, on a computer with Python and Node.js)
From the extracted package root:
  python -m compileall -q backend
  python -m unittest discover -s backend/tests -v
For JavaScript syntax, extract the final ordinary script block from index.html and run
  node --check extracted-script.js
The JSON script blocks in the HTML are data, not JavaScript.
