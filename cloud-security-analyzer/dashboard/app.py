import streamlit as st
import pandas as pd
import subprocess
import json
import os
import matplotlib.pyplot as plt

# ================== AUTHENTICATION ==================
# Default credentials
DEFAULT_USERNAME = "testuser@gmail.com"
DEFAULT_PASSWORD = "tester"

# User data file
USER_DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "users.json")

# Initialize session state for authentication
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "current_user" not in st.session_state:
    st.session_state.current_user = None

# Load users from file
def load_users():
    if os.path.exists(USER_DATA_FILE):
        with open(USER_DATA_FILE, "r") as f:
            return json.load(f)
    return {DEFAULT_USERNAME: DEFAULT_PASSWORD}

# Save users to file
def save_users(users):
    with open(USER_DATA_FILE, "w") as f:
        json.dump(users, f, indent=4)

# ================== LOGIN PAGE ==================
def show_login():
    st.set_page_config(
        page_title="Login - Cloud Security Analyzer",
        layout="centered"
    )
    
    # Custom CSS for login page
    st.markdown("""
    <style>
    .stApp {
        background-color: #ffffff;
    }
    .login-container {
        background-color: #f8f9fa;
        padding: 40px;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    .login-title {
        text-align: center;
        color: #1e3a8a;
        font-size: 28px;
        font-weight: bold;
        margin-bottom: 30px;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown('<p class="login-title">☁️ Cloud Security Analyzer</p>', unsafe_allow_html=True)
    
    # Initialize session state for registration toggle
    if "show_register" not in st.session_state:
        st.session_state.show_register = False
    
    # Center the login form
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        if not st.session_state.show_register:
            st.markdown("### 🔐 Login")
            
            username = st.text_input("Email / Username", placeholder="Enter your email")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            
            login_button = st.button("Login", type="primary", use_container_width=True)
            
            if login_button:
                users = load_users()
                if username in users and users[username] == password:
                    st.session_state.authenticated = True
                    st.session_state.current_user = username
                    st.rerun()
                else:
                    st.error("Invalid username or password")
            
            st.markdown("---")
            st.markdown("### New User?")
            if st.button("Create New Account", use_container_width=True):
                st.session_state.show_register = True
                st.rerun()
        
        else:
            st.markdown("### 👤 Create New Account")
            
            new_username = st.text_input("Email / Username", placeholder="Enter your email")
            new_password = st.text_input("Password", type="password", placeholder="Enter your password")
            confirm_password = st.text_input("Confirm Password", type="password", placeholder="Confirm your password")
            
            create_button = st.button("Create Account", type="primary", use_container_width=True)
            
            if create_button:
                if not new_username or not new_password:
                    st.error("Please fill in all fields")
                elif new_password != confirm_password:
                    st.error("Passwords do not match")
                else:
                    users = load_users()
                    if new_username in users:
                        st.error("Username already exists")
                    else:
                        users[new_username] = new_password
                        save_users(users)
                        st.success("Account created successfully! Please login.")
                        st.session_state.show_register = False
                        st.rerun()
            
            st.markdown("---")
            if st.button("Back to Login", use_container_width=True):
                st.session_state.show_register = False
                st.rerun()

# ================== MAIN DASHBOARD ==================
def show_dashboard():
    # ================== INITIAL SETUP ==================
    st.set_page_config(
        page_title="Intelligent Cloud Infrastructure Security Analyzer",
        layout="wide"
    )

    if "analysis_done" not in st.session_state:
        st.session_state.analysis_done = False
               
    if "selected_services" not in st.session_state:
        st.session_state.selected_services = []

    # Get the base directory (cloud-security-analyzer folder)
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # Paths
    CLOUD_FILE = os.path.join(BASE_DIR, "config/clouds.json")
    REPORT_PATH = os.path.join(BASE_DIR, "reports/final_security_report.csv")
    SUMMARY_PATH = os.path.join(BASE_DIR, "reports/summary_report.txt")

    # Ensure config folder & file exist
    os.makedirs(os.path.dirname(CLOUD_FILE), exist_ok=True)

    if not os.path.exists(CLOUD_FILE):
        with open(CLOUD_FILE, "w") as f:
            json.dump({"clouds": []}, f)

    # Load cloud config
    with open(CLOUD_FILE, "r") as f:
        cloud_data = json.load(f)

    clouds = cloud_data["clouds"]

    # Logout button in sidebar
    with st.sidebar:
        st.markdown("### 👤 User")
        st.markdown(f"**{st.session_state.current_user}**")
        if st.button("Logout", type="secondary"):
            st.session_state.authenticated = False
            st.session_state.current_user = None
            st.rerun()

    # ================== TITLE ==================
    st.title("☁️ Intelligent Cloud Infrastructure Security Analyzer")
    st.markdown(
        "Analyze cloud infrastructure security, detect misconfigurations, "
        "and identify risks using rule-based techniques."
    )
    st.divider()

    # ================== CLOUD CONFIGURATION ==================
    st.subheader("⚙️ Cloud Configuration")
    col1, col2 = st.columns(2)

    with col1:
        if clouds:
            selected_cloud = st.selectbox(
                "Select Cloud Environment",
                [c["name"] for c in clouds]
            )
        else:
            selected_cloud = None
            st.info("No cloud environment added yet.")

        with st.expander("➕ Add Cloud Environment"):
            cloud_name = st.text_input("Cloud Name")
            provider = st.selectbox("Cloud Provider", ["AWS"])
            account_id = st.text_input("AWS Account ID (optional)")

            if st.button("Add Cloud"):
                if cloud_name:
                    cloud_data["clouds"].append({
                        "name": cloud_name,
                        "provider": provider,
                        "account_id": account_id
                    })
                    with open(CLOUD_FILE, "w") as f:
                        json.dump(cloud_data, f, indent=4)
                    st.success("Cloud added. Reload page.")
                else:
                    st.error("Cloud name required.")

    with col2:
        services = st.multiselect(
            "Select Services to Analyze",
            ["IAM", "S3", "EC2", "Network", "CloudTrail", "Compliance"]
        )

        run_scan = st.button("▶ Run Security Analysis")

    # ================== RUN ANALYSIS ==================
    if run_scan:
        if not selected_cloud:
            st.warning("Select a cloud environment.")
        elif not services:
            st.warning("Select at least one service.")
        else:
            st.info("Running security analysis...")
            st.session_state.selected_services = services

            if "S3" in services:
                subprocess.run(["python", "collector/s3_collector.py"], cwd=BASE_DIR)
                subprocess.run(["python", "processor/s3_processor.py"], cwd=BASE_DIR)
                subprocess.run(["python", "detector/s3_detector.py"], cwd=BASE_DIR)

            if "IAM" in services:
                subprocess.run(["python", "collector/iam_collector.py"], cwd=BASE_DIR)
                subprocess.run(["python", "processor/iam_processor.py"], cwd=BASE_DIR)
                subprocess.run(["python", "detector/iam_detector.py"], cwd=BASE_DIR)

            if "EC2" in services:
                subprocess.run(["python", "collector/ec2_collector.py"], cwd=BASE_DIR)
                subprocess.run(["python", "processor/ec2_processor.py"], cwd=BASE_DIR)
                subprocess.run(["python", "detector/ec2_detector.py"], cwd=BASE_DIR)

            if "Network" in services:
                subprocess.run(["python", "collector/sg_collector.py"], cwd=BASE_DIR)
                subprocess.run(["python", "processor/sg_processor.py"], cwd=BASE_DIR)
                subprocess.run(["python", "detector/sg_detector.py"], cwd=BASE_DIR)

            if "CloudTrail" in services:
                subprocess.run(["python", "collector/cloudtrail_collector.py"], cwd=BASE_DIR)
                subprocess.run(["python", "processor/cloudtrail_processor.py"], cwd=BASE_DIR)
                subprocess.run(["python", "detector/cloudtrail_detector.py"], cwd=BASE_DIR)

            if "Compliance" in services:
                subprocess.run(["python", "compliance/cis_checks.py"], cwd=BASE_DIR)

            subprocess.run(["python", "reporter/final_report_generator.py"], cwd=BASE_DIR)
            subprocess.run(["python", "reporter/summary_generator.py"], cwd=BASE_DIR)

            st.session_state.analysis_done = True
            st.success("Security analysis completed!")
     
    # ================== RESULTS ==================
    if st.session_state.analysis_done and os.path.exists(REPORT_PATH):

        df = pd.read_csv(REPORT_PATH)

        # 🔹 Normalize service names
        service_map = {
            "IAM Rule": "IAM",
            "S3 Rule": "S3",
            "EC2 Rule": "EC2",
            "Security Group Rule": "Network",
            "CloudTrail Rule": "CloudTrail",
            "Compliance": "Compliance"
        }

        df["service"] = df["source"].map(service_map)

        # Filter by selected services
        df = df[df["service"].isin(st.session_state.selected_services)]
     
        # ================== ALERTS ==================
        st.divider()
        st.header("🚨 Security Alerts (Rule-Based)")

        df_rules = df[df["source"].str.contains("Rule")]

        if df_rules.empty:
            st.info("No rule-based security alerts.")
        else:
            st.dataframe(df_rules, use_container_width=True)

        # ================== SUMMARY ==================
        st.divider()
        st.header("📊 Security Summary")

        for svc in st.session_state.selected_services:
            svc_df = df_rules[df_rules["service"] == svc]
            st.markdown(f"### 🔐 {svc}")
            st.write(f"High: {len(svc_df[svc_df['severity']=='HIGH'])}")
            st.write(f"Medium: {len(svc_df[svc_df['severity']=='MEDIUM'])}")
            st.write(f"Low: {len(svc_df[svc_df['severity']=='LOW'])}")

        # ================== ANALYTICS ==================
          
        st.divider()
        st.header("📈 Security Risk Analytics")
        
        col1, col2 = st.columns(2)
        
        # ================= Alert Severity Distribution =================
        with col1:
            st.subheader("🔴 Alert Severity Distribution")
        
            # Use all 4 severity levels: Critical, High, Medium, Low
            severity_order = ["CRITICAL", "HIGH", "MEDIUM", "LOW"]
            severity_counts = (
                df_rules["severity"]
                .value_counts()
                .reindex(severity_order)
                .fillna(0)
            )
        
            # Colors for each severity level
            severity_colors = {
                "CRITICAL": "#dc3545",  # Red
                "HIGH": "#fd7e14",       # Orange
                "MEDIUM": "#ffc107",     # Yellow
                "LOW": "#20c997"         # Teal/Green
            }
            colors = [severity_colors.get(sev, "#6c757d") for sev in severity_order]
        
            fig1, ax1 = plt.subplots(figsize=(7, 4))
            fig1.patch.set_facecolor("#1e1e1e")
            ax1.set_facecolor("#1e1e1e")
        
            bars1 = ax1.bar(
                severity_order,
                severity_counts.values,
                color=colors,
                edgecolor="white",
                linewidth=1.2
            )
        
            # Add value labels on bars
            for bar in bars1:
                height = bar.get_height()
                if height > 0:
                    ax1.annotate(f'{int(height)}',
                                xy=(bar.get_x() + bar.get_width() / 2, height),
                                xytext=(0, 5),
                                textcoords="offset points",
                                ha='center', va='bottom',
                                color="white", fontsize=14, fontweight='bold')
        
            ax1.set_xlabel("Severity Level", color="white", fontsize=12, fontweight='bold')
            ax1.set_ylabel("Number of Alerts", color="white", fontsize=12, fontweight='bold')
            ax1.set_title("Alert Severity Distribution", color="white", fontsize=14, fontweight='bold', pad=15)
        
            ax1.tick_params(colors="white", labelsize=11)
            ax1.set_ylim(0, max(severity_counts.values) * 1.3 if max(severity_counts.values) > 0 else 2)
            
            # Add grid
            ax1.grid(axis='y', alpha=0.3, color="white")
            ax1.spines['top'].set_visible(False)
            ax1.spines['right'].set_visible(False)
            ax1.spines['bottom'].set_color("white")
            ax1.spines['left'].set_color("white")
        
            st.pyplot(fig1)
        
        # ================= Risk Score Distribution =================
        with col2:
            st.subheader("⚠️ Risk Score Distribution")
        
            df_risk = df_rules.copy()
        
            # 5 risk score ranges
            bins = [0, 20, 40, 60, 80, 100]
            labels = ["0-20 (Low)", "21-40 (Moderate)", "41-60 (Elevated)", "61-80 (High)", "81-100 (Critical)"]
        
            df_risk["risk_level"] = pd.cut(
                df_risk["risk_score"],
                bins=bins,
                labels=labels,
                include_lowest=True,
                right=True
            )
        
            risk_counts = df_risk["risk_level"].value_counts().reindex(labels).fillna(0)
        
            # Colors for risk levels (gradient from green to red)
            risk_colors = [
                "#20c997",  # Low - Teal
                "#17a2b8",  # Moderate - Cyan
                "#ffc107",  # Elevated - Yellow
                "#fd7e14",  # High - Orange
                "#dc3545"   # Critical - Red
            ]
        
            fig2, ax2 = plt.subplots(figsize=(7, 4))
            fig2.patch.set_facecolor("#1e1e1e")
            ax2.set_facecolor("#1e1e1e")
        
            bars2 = ax2.bar(
                ["Low", "Moderate", "Elevated", "High", "Critical"],
                risk_counts.values,
                color=risk_colors,
                edgecolor="white",
                linewidth=1.2
            )
        
            # Add value labels on bars
            for bar in bars2:
                height = bar.get_height()
                if height > 0:
                    ax2.annotate(f'{int(height)}',
                                xy=(bar.get_x() + bar.get_width() / 2, height),
                                xytext=(0, 5),
                                textcoords="offset points",
                                ha='center', va='bottom',
                                color="white", fontsize=14, fontweight='bold')
        
            ax2.set_xlabel("Risk Score Range", color="white", fontsize=12, fontweight='bold')
            ax2.set_ylabel("Number of Incidents", color="white", fontsize=12, fontweight='bold')
            ax2.set_title("Risk Score Distribution", color="white", fontsize=14, fontweight='bold', pad=15)
        
            ax2.tick_params(colors="white", labelsize=10)
            ax2.set_ylim(0, max(risk_counts.values) * 1.3 if max(risk_counts.values) > 0 else 2)
            
            # Add grid
            ax2.grid(axis='y', alpha=0.3, color="white")
            ax2.spines['top'].set_visible(False)
            ax2.spines['right'].set_visible(False)
            ax2.spines['bottom'].set_color("white")
            ax2.spines['left'].set_color("white")
        
            st.pyplot(fig2)


    # ================== FOOTER ==================
    st.divider()
    st.caption(
        "© 2026 Intelligent Cloud Infrastructure Security Analyzer | "
        "Final Year Project | Developed by Sujel Ram"
    )

# ================== MAIN APP ==================
if __name__ == "__main__":
    if st.session_state.authenticated:
        show_dashboard()
    else:
        show_login()


