# SkillWallet — Identity & Access Management (IAM)

SkillWallet is an identity-management project focused on centralized identity, user/group administration, authentication concepts, and access-management workflows for a Zero Trust architecture.

## Project Overview

SkillWallet explores how a centralized Identity Provider (IdP) can support application authentication and group-based access decisions. Keycloak is the selected IAM platform, with OpenID Connect (OIDC) and OAuth 2.0 as the intended standards-based integration protocols.

## Key Areas

- **Identity Dashboard:** Overview of IAM entities and project milestones.
- **User Management:** Demonstration user records, status, group memberships, and MFA status.
- **Group Management:** Group organization and membership overview.
- **OIDC Client Registry:** Illustrative client identifiers, protocol, client type, and redirect URI configuration.
- **Token Claims:** Example identity and group claims, with claim explanations.
- **MFA Overview:** OTP/MFA concepts and enrollment-status view.
- **Security Analysis:** Threat model, trust boundaries, and recommended mitigations.

## Architecture

The intended identity flow is:

`User → Application → Identity Provider (Keycloak) → OIDC tokens/claims → Application token validation and access policy`

Keycloak is intended to centrally manage users, credentials, realms, groups, authentication policies, and SSO. Group claims can provide authorization signals to integrated applications, which must validate tokens and apply their own access policies.

## Technology Stack

- Python
- Streamlit
- Pandas
- Keycloak (selected Identity Provider for the intended deployment)
- OpenID Connect (OIDC)
- OAuth 2.0
- JWT claims

## Run the Dashboard

1. Install Python 3.10 or newer.
2. Download or clone this repository.
3. In a terminal, change into the project directory.
4. Install dependencies:

   `python -m pip install -r requirements.txt`

5. Launch:

   `streamlit run app.py`

The dashboard opens at `http://localhost:8501` by default.

## Repository Structure

```text
SkillWallet-IAM/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── docs/
    └── PROJECT_REPORT.md
```

## Security Considerations

The project documentation discusses credential theft, token theft, redirect URI misconfiguration, excessive privileges, administrator compromise, identity-provider availability, and client-secret exposure. Recommended controls include MFA, least privilege, exact redirect URI allowlists, secure secret storage, token validation, TLS, audit logging, backups, and monitoring.

## Implementation Status

The repository currently contains a runnable dashboard with demonstration records and illustrative token claims. The local Keycloak server deployment and live authentication/OIDC/MFA integration were not completed in the available environment. The dashboard is intended to present the IAM architecture and workflows; the live Keycloak configuration remains a required next step for operational verification.
