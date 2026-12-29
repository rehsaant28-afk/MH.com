# Aladdin AI — Upgrade Notes

## Integrated engineering and security phase

- Set the default CORS allowlist to the known GitHub Pages origin (`https://rehsaant28-afk.github.io`) while retaining local development origins; Render Blueprint now sets the same exact origin.
- Bumped the PWA service-worker cache to v4 so browsers fetch the updated shell after deployment.

- Preserved the full existing Aladdin AI workspace UI and existing module navigation.
- Aligned the frontend API base URL with the Render backend URL already used by the project.
- Kept chat, code generation, code review, and admin routes in one FastAPI backend contract.
- Added database-backed email approval requests with explicit Approve/Deny action, 10-minute expiry, and one-time use.
- Moved admin sessions to short-lived server-validated bearer tokens held in frontend memory only. This avoids relying on third-party cookies between GitHub Pages and Render; a page refresh intentionally requires a fresh owner approval and password login.
- Added PBKDF2-SHA256 admin password-hash verification, database-backed login throttling, audit events, server-side session revocation, and no-store admin responses.
- Added CORS support for the Authorization header and removed credentialed cross-site cookie dependence.
- Added per-IP rate limits for chat, code generation, and code review.
- Added database readiness checks, SQLite WAL mode, database connection cleanup, security response headers, and campaign provider persistence migration.
- Removed fabricated pending-payout figures; the dashboard now reports that payout tracking is not implemented.
- Added an offline PWA fallback page and updated service-worker cache version.
- Added automated backend tests for approval, denial, password checks, session revocation, CORS, health/readiness, and frontend API response contracts.

## Not claimed as live/production verified

- SMTP delivery and real inbox behavior.
- Real AI provider requests and model availability.
- Render deployment, persistent-disk behavior, and actual GitHub Pages CORS in a live browser.
- Real image/video generation, full Android virtualization, public user registration/login, cloud file storage, and payment processing. These require dedicated provider or infrastructure integrations and are not represented as completed features.
