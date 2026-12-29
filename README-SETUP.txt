ALADDIN AI — INTEGRATED WORKSPACE + BACKEND PACKAGE (v3)

PROJECT STRUCTURE
- index.html: preserved full original Aladdin AI workspace, with admin frontend/backend integration updates
- manifest.webmanifest, sw.js, offline.html, icons/: installable PWA shell and offline fallback
- render.yaml: Render Blueprint
- backend/: FastAPI service, AI chat, code generation/review, admin APIs, email approval

GITHUB PAGES + RENDER
1. Back up your GitHub repository before replacing anything.
2. Upload the contents of this package to the repository root, preserving backend/ and render.yaml.
3. GitHub Pages must serve index.html at the repo site root.
4. Render Blueprint rootDir is backend; build command installs requirements.txt; start command runs uvicorn app:app.
5. Keep the persistent disk mounted at /var/data. DATABASE_PATH is /var/data/aladdin.sqlite3.
6. Set ALLOWED_ORIGINS to the exact GitHub Pages origin only, for example https://YOUR-USERNAME.github.io (no repository path).
7. Set AI_API_KEY and optional AI_BASE_URL in Render only. Never put provider secrets in frontend files.

ADMIN PORTAL — EMAIL APPROVAL + PASSWORD
1. Generate a password hash locally from the backend directory: python generate_admin_hash.py
2. Set ADMIN_USERNAME and ADMIN_PASSWORD_HASH in Render. Do not set ADMIN_PASSWORD when using the hash.
3. Set ADMIN_SESSION_SECRET to a long random secret (at least 32 random bytes). Keep it in Render only.
4. Set ADMIN_ALERT_EMAIL to the owner inbox that receives approval requests.
5. Configure SMTP_HOST, SMTP_PORT, SMTP_USERNAME, SMTP_PASSWORD and SMTP_FROM. For Gmail, use an App Password, not the normal account password.
6. Set BACKEND_PUBLIC_URL to the exact Render service URL.
7. The owner opens the email approval page and explicitly chooses Approve or Deny. The approval expires after 10 minutes and can be used once.
8. After approval, the backend verifies the password and returns a short-lived bearer token. The frontend holds it in memory only; refreshing the page logs the admin out and requires a new approval. This avoids cross-site cookie restrictions between github.io and onrender.com.
9. Enable MFA on the owner email account. Email approval is only as secure as that inbox.

RENDER ENVIRONMENT VARIABLES
AI_API_KEY, AI_MODEL, AI_BASE_URL (optional), ALLOWED_ORIGINS,
ADMIN_USERNAME, ADMIN_PASSWORD_HASH, ADMIN_SESSION_SECRET,
ADMIN_ALERT_EMAIL, SMTP_HOST, SMTP_PORT, SMTP_USERNAME, SMTP_PASSWORD,
SMTP_FROM, BACKEND_PUBLIC_URL, DATABASE_PATH.

IMPORTANT HONEST LIMITATIONS
- /health checks service/database and reports whether AI/admin/email settings exist; it does not prove that the AI provider or SMTP can successfully respond.
- Real SMTP delivery, actual AI provider calls, Render deployment and live GitHub Pages browser integration require your own deployment credentials and must be tested after deploy.
- Browser-based Android simulator is a UI simulator, not a real Android virtual machine. Media generation, real cloud storage, billing and public user login need their respective service integrations.
- The quota toggles and local ad settings in the existing frontend are local workspace controls unless a corresponding protected backend integration is added; do not treat them as enforced server billing/usage limits.
- No developer can guarantee zero errors in every browser/network/provider. This package includes automated local checks; use the deployment checklist below.

LOCAL VALIDATION
Run from the extracted project root:
  python -m compileall -q backend
  node --check <(python -c "import re; s=open('index.html').read(); print(re.findall(r'<script>(.*?)</script>',s,re.S)[-1])")
  python -m unittest discover -s backend/tests -v

DEPLOYMENT CHECKLIST
- Render logs show successful startup; GET /health returns status ok and database connected.
- GET /docs loads.
- POST /api/chat works with a valid AI provider key.
- POST /api/code/generate and /api/code/review work.
- Admin email arrives; Approve enables password step; Deny blocks it; expired links fail.
- Admin login succeeds; protected overview works; wrong password fails; logout revokes the token.
- Browser console has no CORS/network errors on the actual GitHub Pages domain.
- Test mobile install/offline shell and reconnect behavior.
