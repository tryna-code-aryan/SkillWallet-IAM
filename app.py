import streamlit as st
import pandas as pd
import json
import base64
from datetime import datetime, timezone

st.set_page_config(
    page_title="SkillWallet IAM",
    page_icon="🔐",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

if "users" not in st.session_state:
    st.session_state.users = [
        {"username": "aryan.demo", "email": "aryan.demo@example.test",
         "groups": ["developers"], "status": "Active", "mfa": "Demo enrolled"},
        {"username": "admin.demo", "email": "admin.demo@example.test",
         "groups": ["admins"], "status": "Active", "mfa": "Demo enrolled"},
        {"username": "user.demo", "email": "user.demo@example.test",
         "groups": ["users"], "status": "Active", "mfa": "Not enrolled"},
        {"username": "qa.demo", "email": "qa.demo@example.test",
         "groups": ["developers", "users"], "status": "Disabled",
         "mfa": "Not enrolled"},
    ]

if "groups" not in st.session_state:
    st.session_state.groups = {
        "admins": "Administrative group",
        "developers": "Development team",
        "users": "Standard users"
    }

users = st.session_state.users
groups = st.session_state.groups

# ---------------- STYLE ----------------

st.markdown("""
<style>
.block-container {padding-top: 1.5rem;}
[data-testid="stMetric"] {
    background: rgba(100,100,100,0.06);
    padding: 15px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🔐 SkillWallet")
st.sidebar.caption("Identity & Access Management")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Users",
        "Groups",
        "OIDC Clients",
        "Token Inspector",
        "Access Control",
        "MFA",
        "Security Analysis"
    ]
)

st.sidebar.divider()
st.sidebar.warning("Demo environment — identity operations are local to this app.")
st.sidebar.caption("SkillWallet IAM Demo")

# ---------------- OVERVIEW ----------------

if page == "Overview":

    st.title("SkillWallet Identity Dashboard")
    st.caption("Centralized Identity & Access Management")

    active_users = sum(u["status"] == "Active" for u in users)
    disabled_users = sum(u["status"] == "Disabled" for u in users)
    enrolled = sum(u["mfa"] == "Demo enrolled" for u in users)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Users", len(users))
    c2.metric("Active Users", active_users)
    c3.metric("Groups", len(groups))
    c4.metric("Demo MFA Enrollment", f"{enrolled}/{len(users)}")

    st.subheader("Identity System Overview")

    left, right = st.columns(2)

    with left:
        st.write("### User Status")
        st.bar_chart(pd.DataFrame({
            "Users": [active_users, disabled_users]
        }, index=["Active", "Disabled"]))

    with right:
        st.write("### Group Distribution")
        group_counts = {
            g: sum(g in u["groups"] for u in users)
            for g in groups
        }
        st.bar_chart(pd.DataFrame({
            "Members": group_counts
        }))

    st.subheader("IAM Architecture")

    st.code(
        """
User
  ↓
Application
  ↓
Identity Provider (Keycloak)
  ↓
Authentication / OIDC
  ↓
Identity Token + Group Claims
  ↓
Application Access Policy
        """,
        language="text"
    )

    st.info(
        "This dashboard demonstrates IAM concepts. "
        "The Keycloak identity provider is not connected."
    )

# ---------------- USERS ----------------

elif page == "Users":

    st.title("User Management")

    search = st.text_input("Search users")

    filtered = [
        u for u in users
        if search.lower() in u["username"].lower()
        or search.lower() in u["email"].lower()
    ]

    st.dataframe(
        pd.DataFrame(filtered),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Create Demo User")

    with st.form("create_user"):

        username = st.text_input("Username")
        email = st.text_input("Email")
        selected_groups = st.multiselect(
            "Groups",
            list(groups.keys())
        )

        submitted = st.form_submit_button("Create User")

        if submitted:

            if not username or not email:
                st.error("Username and email are required.")

            elif any(u["username"] == username for u in users):
                st.error("Username already exists.")

            else:
                users.append({
                    "username": username,
                    "email": email,
                    "groups": selected_groups,
                    "status": "Active",
                    "mfa": "Not enrolled"
                })

                st.success(f"Demo user {username} created.")
                st.rerun()

    st.divider()

    st.subheader("Manage User")

    selected_user = st.selectbox(
        "Select user",
        [u["username"] for u in users]
    )

    user = next(u for u in users if u["username"] == selected_user)

    st.json(user)

    col1, col2 = st.columns(2)

    with col1:
        if user["status"] == "Active":

            if st.button("Disable User"):
                user["status"] = "Disabled"
                st.rerun()

        else:

            if st.button("Enable User"):
                user["status"] = "Active"
                st.rerun()

    with col2:

        if st.button("Delete Demo User"):

            st.session_state.users.remove(user)
            st.rerun()

    st.subheader("Edit Group Membership")

    new_groups = st.multiselect(
        "Assign groups",
        list(groups.keys()),
        default=user["groups"],
        key=f"group_edit_{selected_user}"
    )

    if st.button("Update Membership"):

        user["groups"] = new_groups
        st.success("Membership updated.")
        st.rerun()

# ---------------- GROUPS ----------------

elif page == "Groups":

    st.title("Groups & Membership")

    for group, description in groups.items():

        members = [
            u["username"]
            for u in users
            if group in u["groups"]
        ]

        with st.expander(f"{group} — {len(members)} members"):

            st.write(description)

            if members:
                st.write("**Members:**")
                for member in members:
                    st.write(f"• {member}")
            else:
                st.write("No members.")

    st.divider()

    st.subheader("Create Group")

    new_group = st.text_input("Group name")
    description = st.text_input("Group description")

    if st.button("Create Group"):

        if new_group and new_group not in groups:

            groups[new_group] = description
            st.success("Group created.")
            st.rerun()

        elif new_group in groups:
            st.error("Group already exists.")

# ---------------- OIDC CLIENTS ----------------

elif page == "OIDC Clients":

    st.title("OIDC Client Registry")

    clients = [
        {
            "Client ID": "skillwallet-web",
            "Client Type": "Confidential",
            "Protocol": "OpenID Connect",
            "Redirect URI": "http://localhost:8501/*"
        },
        {
            "Client ID": "demo-dashboard",
            "Client Type": "Public",
            "Protocol": "OpenID Connect",
            "Redirect URI": "http://localhost:8501/*"
        }
    ]

    st.dataframe(
        pd.DataFrame(clients),
        use_container_width=True,
        hide_index=True
    )

    st.subheader("OIDC Configuration Concepts")

    st.markdown("""
    - **Client ID:** Identifies the application.
    - **Client Type:** Public or confidential.
    - **Redirect URI:** Destination after authentication.
    - **Protocol:** OpenID Connect.
    - **Group Mapper:** Adds group membership claims.
    """)

    st.warning("These client entries are illustrative and are not registered in Keycloak.")

# ---------------- TOKEN INSPECTOR ----------------

elif page == "Token Inspector":

    st.title("JWT Token Inspector")

    st.caption(
        "Decode a JWT payload locally for inspection. "
        "Decoding does not verify the signature."
    )

    token_input = st.text_area(
        "Paste JWT",
        placeholder="header.payload.signature",
        height=120
    )

    if st.button("Decode Token"):

        try:

            parts = token_input.strip().split(".")

            if len(parts) != 3:
                st.error("JWT should contain three sections.")
            else:

                payload_part = parts[1]

                payload_part += "=" * (-len(payload_part) % 4)

                decoded = base64.urlsafe_b64decode(
                    payload_part
                ).decode("utf-8")

                claims = json.loads(decoded)

                st.success("Payload decoded. Signature is NOT verified.")

                st.json(claims)

                st.subheader("Claim Analysis")

                claim_descriptions = {
                    "iss": "Issuer — identity provider",
                    "sub": "Subject — user identifier",
                    "aud": "Audience — intended recipient",
                    "exp": "Expiration time",
                    "iat": "Issued-at time",
                    "preferred_username": "Username",
                    "groups": "Group membership"
                }

                for claim, meaning in claim_descriptions.items():

                    if claim in claims:

                        st.write(
                            f"**{claim}** — {meaning}"
                        )

        except Exception as e:
            st.error(f"Unable to decode token: {e}")

    st.divider()

    st.subheader("Illustrative Group Claim")

    st.json({
        "sub": "demo-user-001",
        "preferred_username": "developer.demo",
        "groups": ["developers"],
        "aud": ["skillwallet-web"],
        "note": "Example only — not an issued or signed token"
    })

# ---------------- ACCESS CONTROL ----------------

elif page == "Access Control":

    st.title("RBAC Policy Simulator")

    st.caption(
        "Demonstrates group-based authorization decisions. "
        "This is a local policy simulation, not enforcement by a protected application."
    )

    selected = st.selectbox(
        "Select user",
        [u["username"] for u in users]
    )

    user = next(u for u in users if u["username"] == selected)

    resources = {
        "View Dashboard": ["users", "developers", "admins"],
        "Manage Users": ["admins"],
        "Manage Applications": ["admins", "developers"],
        "View Reports": ["users", "developers", "admins"],
        "Manage Security Settings": ["admins"]
    }

    st.write("### User Context")

    st.write("**Username:**", user["username"])
    st.write("**Status:**", user["status"])
    st.write("**Groups:**", user["groups"])

    resource = st.selectbox(
        "Protected resource",
        list(resources.keys())
    )

    allowed_groups = resources[resource]

    if user["status"] != "Active":

        decision = "DENY"

        reason = "Account is disabled."

    elif any(g in allowed_groups for g in user["groups"]):

        decision = "ALLOW"

        reason = "User belongs to an authorized group."

    else:

        decision = "DENY"

        reason = "Required group membership is missing."

    if decision == "ALLOW":

        st.success(f"ACCESS {decision}")

    else:

        st.error(f"ACCESS {decision}")

    st.write("**Decision reason:**", reason)

    st.write("**Authorized groups:**", allowed_groups)

# ---------------- MFA ----------------

elif page == "MFA":

    st.title("Multi-Factor Authentication")

    st.caption("MFA status demonstration — not real OTP enrollment.")

    df = pd.DataFrame([
        {
            "Username": u["username"],
            "Account Status": u["status"],
            "MFA Status": u["mfa"]
        }
        for u in users
    ])

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    selected = st.selectbox(
        "Select user for MFA status demonstration",
        [u["username"] for u in users],
        key="mfa_user"
    )

    user = next(u for u in users if u["username"] == selected)

    if st.button("Toggle Demo MFA Status"):

        user["mfa"] = (
            "Demo enrolled"
            if user["mfa"] == "Not enrolled"
            else "Not enrolled"
        )

        st.rerun()

    st.info(
        "Real MFA requires an identity provider authentication flow, "
        "authenticator enrollment, and OTP verification."
    )

# ---------------- SECURITY ----------------

elif page == "Security Analysis":

    st.title("Security Analysis & Threat Model")

    threats = [
        ["Credential Theft", "Credentials compromised",
         "MFA, password protections, user education"],
        ["Token Theft", "Bearer token stolen",
         "Short expiry, secure storage, TLS"],
        ["Redirect URI Attack", "Authorization response misdirected",
         "Strict redirect URI validation"],
        ["Excessive Privileges", "Unauthorized access",
         "Least privilege and group review"],
        ["Admin Compromise", "IAM configuration modified",
         "Admin MFA, audit logs, restricted access"],
        ["IdP Outage", "Authentication unavailable",
         "Monitoring, backups, recovery planning"],
        ["Secret Exposure", "Client secrets leaked",
         "Secret manager, rotation, no Git commits"]
    ]

    st.dataframe(
        pd.DataFrame(
            threats,
            columns=["Threat", "Risk", "Mitigation"]
        ),
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Zero Trust Principles")

    principles = [
        "Verify identity",
        "Least privilege",
        "Validate token issuer, audience, expiry, and signature",
        "Use secure communication",
        "Monitor and audit access",
        "Re-evaluate authorization"
    ]

    for p in principles:
        st.markdown(f"✓ {p}")

    st.subheader("Architecture Trust Boundaries")

    st.code(
        """
User / Browser
     |
     v
Application
     |
     v
Identity Provider
     |
     v
Authentication & Token Issuance
     |
     v
Token Validation
     |
     v
Authorization Policy
     |
     v
Protected Resource
        """,
        language="text"
    )

st.sidebar.caption("SkillWallet IAM | Demonstration Environment")
