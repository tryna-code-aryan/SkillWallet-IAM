# SkillWallet — Identity and Access Management Prototype

## 1. Requirement Analysis and Problem Definition
Applications often maintain separate login systems, making user lifecycle management, access control, and security policy administration difficult to centralize. SkillWallet explores a centralized Identity Provider (IdP) model in which identity verification and group membership are managed centrally. Keycloak is the intended IdP for the full implementation.

## 2. Identity Architecture and Protocol Selection
Keycloak is selected as the intended centralized IAM platform. OpenID Connect (OIDC), built on OAuth 2.0, is planned for application authentication and token-based integration. The intended flow is: user → application → IdP authentication → tokens/claims → application validates tokens and applies authorization policies. OIDC discovery is intended to support integration.

## 3. Identity Management Platform
The prototype displays sample users and groups. The intended live platform would manage user accounts, credentials, lifecycle status, realm configuration, group membership, and SSO through Keycloak. Current dashboard data is static and does not persist changes.

## 4. OIDC Client and Group Claim
The dashboard displays mock client records and illustrative group claims. In the live implementation, an OIDC client would be registered with appropriate client authentication and exact redirect URIs. A group mapper would add group membership to token claims. Applications must validate token signature, issuer, audience, and expiry before using claims.

## 5. Token Generation and Access Control
The token inspector displays an illustrative claims object containing username, subject, issuer, audience, and groups. It is not a signed JWT. A real Keycloak deployment would issue signed ID/access tokens and downstream applications would validate them. Group membership alone is not a complete authorization policy; application policy must map groups to permitted actions.

## 6. Multi-Factor Authentication
The prototype shows sample MFA statuses. No OTP enrollment or verification is implemented. In the live deployment, Keycloak authentication flows and user OTP enrollment would be configured and tested.

## 7. Deployment and Identity Service Management
The intended deployment uses Keycloak. The attempted local deployment was blocked by environment setup: Docker hardware virtualization was disabled, and the extracted Keycloak server folder lacked the expected `kc.bat` launcher. The dashboard was therefore created as a local prototype. OIDC discovery and live identity services have not been verified.

## 8. Testing and Validation
Prototype validation consists of checking that the Streamlit app loads and its pages display sample records. No live authentication, token signing/validation, group enforcement, MFA, discovery endpoint, or federation tests have been performed.

## 9. Security Analysis and Threat Model
| Threat | Risk | Mitigation |
|---|---|---|
| Credential phishing/theft | Unauthorized login | MFA, user education, strong authentication |
| Token theft/replay | Session impersonation | TLS, short token lifetime, secure storage |
| Redirect URI misconfiguration | Authorization response leakage | Exact redirect allowlist |
| Excessive privileges | Unauthorized access | Least privilege and periodic group review |
| Admin account compromise | IdP configuration tampering | Admin MFA, restricted access, audit logs |
| IdP outage | Login disruption | Monitoring, backup, recovery and availability planning |
| Client secret exposure | Client impersonation | Secret manager, rotation, no secrets in repository |

### Trust boundaries
- Browser/user
- Downstream application
- Identity Provider
- Token validation and authorization enforcement

## 10. Advantages, Limitations, and Future Enhancements
### Advantages (intended architecture)
- Centralized identity and account lifecycle
- SSO capability across integrated applications
- Standard protocol integration
- Group/role claims for policy decisions
- Centralized MFA and audit controls

### Limitations of this prototype
- Static demo data
- No Keycloak integration
- No real login, SSO, or federation
- No signed JWT issuance or validation
- No actual group-based enforcement
- No OTP enrollment or enforcement
- No persistent database

### Future enhancements
1. Deploy Keycloak in a supported environment.
2. Create a SkillWallet realm and test users/groups.
3. Register OIDC clients and configure redirect URI/client authentication.
4. Configure group mapper and verify signed tokens.
5. Configure and test OTP/MFA.
6. Add a test application that validates tokens and enforces access policies.
7. Add persistence, automated tests, logging, monitoring, and backup procedures.

## 11. Conclusion
SkillWallet prototype presents a dashboard and documentation for a centralized IAM architecture based on Keycloak, OIDC, OAuth 2.0, token claims, groups, and MFA. The prototype demonstrates the concepts visually and documents the intended configuration, while the live IdP deployment remains incomplete and should be completed in a supported environment before claiming operational authentication or security enforcement.
