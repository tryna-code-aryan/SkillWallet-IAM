import streamlit as st
import pandas as pd
import json
import base64
from datetime import datetime

st.set_page_config(page_title="SkillWallet IAM Prototype", page_icon="🔐", layout="wide")

# Prototype data only: no real identity provider, authentication, or secrets.
USERS = [
    {"username":"aryan.demo","email":"aryan.demo@example.test","groups":["developers"],"status":"Active","mfa":"Demo enrolled"},
    {"username":"admin.demo","email":"admin.demo@example.test","groups":["admins"],"status":"Active","mfa":"Demo enrolled"},
    {"username":"user.demo","email":"user.demo@example.test","groups":["users"],"status":"Active","mfa":"Not enrolled"},
    {"username":"qa.demo","email":"qa.demo@example.test","groups":["developers","users"],"status":"Disabled","mfa":"Not enrolled"},
]
GROUPS = [
    {"name":"admins","description":"Administrative demonstration group","members":1},
    {"name":"developers","description":"Developer demonstration group","members":2},
    {"name":"users","description":"Standard user demonstration group","members":2},
]
CLIENTS = [
    {"client_id":"skillwallet-web","type":"Confidential (demo)","protocol":"OpenID Connect","redirect_uri":"http://localhost:8501/*"},
    {"client_id":"demo-dashboard","type":"Public (demo)","protocol":"OpenID Connect","redirect_uri":"http://localhost:8501/*"},
]
sample_claims = {
    "iss":"http://localhost:8080/realms/SkillWallet (illustrative)",
    "sub":"demo-user-001",
    "preferred_username":"aryan.demo",
    "groups":["developers"],
    "aud":["skillwallet-web"],
    "iat":"<issued-at timestamp>",
    "exp":"<expiry timestamp>",
    "note":"Illustrative payload only. Not a real or signed token."
}

st.sidebar.title("🔐 SkillWallet")
st.sidebar.caption("Identity & Access Management")
page = st.sidebar.radio("Navigation", ["Overview","Users","Groups","OIDC Clients","Token Inspector","MFA Demo","Security Analysis","About & Limitations"])
st.sidebar.divider()
st.sidebar.warning("Prototype mode: data is static/demo-only. No Keycloak connection.")

if page == "Overview":
    st.title("SkillWallet Identity Dashboard")
    st.caption("Centralized identity and access management concept for a Zero Trust environment.")
    c1,c2,c3,c4=st.columns(4)
    c1.metric("Demo users",len(USERS))
    c2.metric("Groups",len(GROUPS))
    c3.metric("OIDC clients",len(CLIENTS))
    c4.metric("MFA demo enrollment","2 / 4")
    st.subheader("Identity service status")
    st.info("Prototype UI is running. Keycloak deployment was blocked by missing server launcher/virtualization setup.")
    st.subheader("Architecture")
    st.code("User → Application → Identity Provider (Keycloak concept) → OIDC tokens with identity/group claims → Application policy decision", language="text")
    st.subheader("Milestone progress")
    milestones = [
        ("Requirement analysis","Documentation prepared"),
        ("Keycloak deployment","Blocked / not deployed"),
        ("Groups & users","Static demonstration records"),
        ("OIDC client & group claim","Configuration concept and sample claims"),
        ("MFA","Enrollment status mockup"),
        ("Testing & validation","UI/demo validation only; no live IdP tests"),
        ("Security analysis","Threat model included"),
        ("Advantages & future enhancements","Included in documentation"),
    ]
    st.table(pd.DataFrame(milestones,columns=["Milestone","Status"]))

elif page == "Users":
    st.title("User Management")
    st.caption("Static sample records; controls do not change a real identity store.")
    df=pd.DataFrame(USERS)
    df["groups"]=df["groups"].apply(lambda x:", ".join(x))
    st.dataframe(df,use_container_width=True,hide_index=True)
    st.subheader("User profile preview")
    selected=st.selectbox("Choose demo user", [u["username"] for u in USERS])
    u=next(x for x in USERS if x["username"]==selected)
    st.json({"username":u["username"],"email":u["email"],"groups":u["groups"],"status":u["status"],"mfa":u["mfa"]})
    st.info("In a live Keycloak system, user creation, credential reset, disablement, and group assignment would be performed in the Admin Console or through its APIs.")

elif page == "Groups":
    st.title("Groups & Membership")
    st.dataframe(pd.DataFrame(GROUPS),use_container_width=True,hide_index=True)
    st.subheader("Membership view")
    for group in GROUPS:
        members=[u["username"] for u in USERS if group["name"] in u["groups"]]
        with st.expander(f"{group['name']} ({len(members)} demo member(s))"):
            st.write(group["description"])
            st.write(", ".join(members) if members else "No members")

elif page == "OIDC Clients":
    st.title("OIDC Client Registry — Demonstration")
    st.dataframe(pd.DataFrame(CLIENTS),use_container_width=True,hide_index=True)
    st.markdown("**Concepts represented:** client identifier, client type, protocol, redirect URI, and group claims.")
    st.warning("These entries are mock configuration records. No client is registered in Keycloak.")

elif page == "Token Inspector":
    st.title("Token Claims Inspector")
    st.caption("Illustrative claims payload. This is not a JWT and has not been signed.")
    st.json(sample_claims)
    payload=base64.urlsafe_b64encode(json.dumps(sample_claims).encode()).decode().rstrip("=")
    st.code(f"header.payload.signature  (illustrative placeholder; not a valid signed JWT)", language="text")
    st.markdown("**Claim meanings**")
    st.table(pd.DataFrame([
        ["iss","Issuer — identity provider that issued a token"],
        ["sub","Subject identifier for the user"],
        ["preferred_username","Human-readable username claim"],
        ["groups","Group membership claim used as an authorization signal"],
        ["aud","Intended audience/client"],
        ["iat / exp","Issued-at and expiry timestamps"],
    ],columns=["Claim","Meaning"]))

elif page == "MFA Demo":
    st.title("Multi-Factor Authentication — Demo Status")
    st.caption("Static status illustration only. No OTP generation, enrollment, or verification is implemented.")
    st.dataframe(pd.DataFrame([{"username":u["username"],"MFA status":u["mfa"]} for u in USERS]),use_container_width=True,hide_index=True)
    st.markdown("**Live Keycloak implementation would:** require OTP setup in authentication flows, have users enroll an authenticator, and test the second-factor challenge.")

elif page == "Security Analysis":
    st.title("Security Analysis & Threat Model")
    threats=[
        ["Credential theft / phishing","User credentials exposed","MFA, phishing-resistant authentication where available, user education"],
        ["Token theft","Bearer token stolen and reused","Short token lifetime, TLS, secure storage, avoid logs"],
        ["Misconfigured redirect URI","Authorization response sent to unintended destination","Exact redirect URI allowlisting; avoid broad wildcards"],
        ["Excessive group privileges","Users gain unintended access","Least privilege, review memberships, separate admin group"],
        ["Compromised administrator","Identity configuration changed maliciously","Protect admin accounts, MFA, audit logs, restricted admin access"],
        ["Identity provider outage","Applications cannot authenticate new sessions","Backups, monitoring, recovery procedures, availability planning"],
        ["Weak client secret handling","Confidential client secret leaked","Secret manager, rotate secrets, never commit secrets to Git"],
    ]
    st.dataframe(pd.DataFrame(threats,columns=["Threat","Risk","Mitigation"]),use_container_width=True,hide_index=True)
    st.subheader("Trust boundaries")
    st.markdown("- End user and browser\n- Downstream application\n- Identity provider (Keycloak in intended deployment)\n- Token validation and application authorization boundary")
    st.subheader("Security principles")
    st.write("Verify identity, validate issuer/audience/signature/expiry, apply least privilege, use TLS, protect secrets, and audit administrative activity.")

elif page == "About & Limitations":
    st.title("About SkillWallet")
    st.write("SkillWallet is a prototype dashboard illustrating centralized IAM concepts using Keycloak as the intended identity provider.")
    st.subheader("Implemented in this prototype")
    st.write("- Dashboard UI and navigation\n- Sample users, groups, clients, and membership\n- Illustrative token claims\n- MFA status visualization\n- Threat-model summary")
    st.subheader("Not implemented / not verified")
    st.write("- Live Keycloak server or realm\n- Real login / SSO\n- Signed JWT issuance or validation\n- Actual OIDC client registration\n- OTP enrollment or enforcement\n- Live access-control enforcement")
    st.subheader("Next steps")
    st.write("Deploy Keycloak, configure realm/users/groups/client/mapper/OTP, replace static demo data with live APIs, and run integration/security tests.")

st.sidebar.caption("SkillWallet • Prototype • Demo data only")
