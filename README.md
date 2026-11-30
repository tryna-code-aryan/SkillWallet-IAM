# SkillWallet — IAM Dashboard Prototype

**Status: Prototype / simulation.** This repository contains a Streamlit dashboard that presents Identity and Access Management (IAM) concepts for a planned Keycloak deployment. It does **not** connect to Keycloak or implement real authentication, SSO, JWT signing/validation, OIDC, or OTP.

## Features
- Overview dashboard and milestone status
- Static demo users and groups
- Mock OIDC client registry
- Illustrative token claims viewer (not a signed JWT)
- MFA status visualization
- Security threats and mitigations

## Run locally
1. Install Python 3.10+.
2. Open a terminal in this repository.
3. Create and activate a virtual environment (optional but recommended):
   - Windows PowerShell: `python -m venv .venv`; `.venv\\Scripts\\Activate.ps1`
   - macOS/Linux: `python -m venv .venv`; `source .venv/bin/activate`
4. Install: `pip install -r requirements.txt`
5. Run: `streamlit run app.py`

The app opens in a browser, usually at `http://localhost:8501`.

## Project structure
- `app.py` — Streamlit UI and static demo data
- `docs/` — project report, architecture, threat model, milestone status
- `requirements.txt` — Python dependencies

## Intended architecture
User → downstream application → Keycloak (planned IdP) → OIDC tokens containing identity/group claims → downstream authorization.

## Milestone status
- Requirement analysis: documented
- Keycloak deployment: not completed (environment/setup blocker)
- Users/groups: represented with static sample data
- OIDC client/group claim: represented conceptually; no live registration
- MFA: status mock only; no OTP
- Testing: UI smoke-test only; no identity integration tests
- Security analysis: documentation and dashboard summary included

## Honest submission note
The UI is a prototype that demonstrates the intended identity architecture and management views. It should not be presented as a deployed or production-secure IdP. The live Keycloak implementation remains future work.
