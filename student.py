
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from streamlit_option_menu import option_menu

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Student Result Analysis",
    page_icon="🎓",
    layout="wide"
)

# ----------------------------------
# PROFESSIONAL LIGHT THEME
# ----------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F3F7FF;
    font-family: 'Segoe UI', sans-serif;
    color: #263D61;
}

.block-container {
    padding-top: 1.8rem;
    padding-bottom: 2rem;
}

/* Headings */
h1 {
    color: #29466D !important;
    font-weight: 800 !important;
    font-size: 2.3rem !important;
}

h2, h3 {
    color: #42658F !important;
    font-weight: 700 !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #E5EEFF,
        #F0EAFE
    );
    border-right: 1px solid #D8E3F5;
}

section[data-testid="stSidebar"] * {
    color: #344F75;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #E1EAF7;
    box-shadow: 0 4px 12px rgba(74, 105, 153, 0.06);
}

div[data-testid="stMetricLabel"] {
    color: #71819B !important;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #527DB6 !important;
    font-weight: 800;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(
        90deg,
        #6D91CF,
        #8C83D9
    );
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: 600;
    transition: 0.3s;
}

.stButton > button:hover {
    background: #557BB8;
    transform: translateY(-2px);
}

/* Input fields */
.stTextInput input {
    border-radius: 9px;
    border: 1px solid #D5E1F0;
}

/* Selectbox */
.stSelectbox div[data-baseweb="select"] {
    border-radius: 9px;
}

/* Dataframe */
div[data-testid="stDataFrame"] {
    border: 1px solid #DCE6F2;
    border-radius: 12px;
    overflow: hidden;
}

/* Alerts */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Dividers */
hr {
    border-color: #DCE6F2;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------
# SIDEBAR NAVIGATION
# ----------------------------------

with st.sidebar:

    st.markdown("""
    <div style="text-align:center; padding:15px 5px;">
        <div style="font-size:48px;">🎓</div>
        <h2 style="color:#34577F !important;
        font-size:21px !important;">
        Student Portal
        </h2>
        <p style="color:#71819B !important;
        font-size:12px;">
        Academic Performance System
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.header("📂 Upload Dataset")

    uploaded_file = st.file_uploader(
        "Upload Student CSV",
        type=["csv"]
    )

    st.markdown("---")

    selected = option_menu(
        menu_title="Navigation",
        options=[
            "Dashboard",
            "Raw Data",
            "Student Result",
            "Topper",
            "Search Student",
            "Subject Analysis",
            "Pass/Fail",
            "Pivot Table"
        ],
        icons=[
            "house",
            "table",
            "bar-chart",
            "trophy",
            "search",
            "book",
            "check-circle",
            "grid"
        ],
        menu_icon="cast",
        default_index=0,
        styles={
            "container": {
                "padding": "5px",
                "background-color": "#E5EEFF"
            },
            "icon": {
                "color": "#6388BA",
                "font-size": "17px"
            },
            "nav-link": {
                "font-size": "14px",
                "text-align": "left",
                "color": "#405B80",
                "margin": "5px",
                "--hover-color": "#D8E6FA"
            },
            "nav-link-selected": {
                "background-color": "#6F91CE",
                "color": "white",
                "font-weight": "600"
            }
        }
    )

    st.markdown("---")
    st.caption("📚 Learn • Analyze • Achieve")


# ----------------------------------
# DATA UPLOAD
# ----------------------------------

st.markdown("""
<div style="
background:linear-gradient(100deg,#DCEBFF,#EEE7FF);
padding:20px;
border-radius:15px;
margin-bottom:20px;">
<h1 style="color:#29466D !important;
font-size:27px !important;">
🎓 Student Result Analysis System
</h1>
<p style="color:#647A9C !important;">
Smart Academic Performance & Result Management
</p>
</div>
""", unsafe_allow_html=True)

if uploaded_file is None:
    st.info("👋 Welcome! Please upload your student CSV file from the sidebar to get started.")

    st.markdown("### ✨ What can you explore?")

    col1, col2, col3 = st.columns(3)

    col1.info("📊 **Result Analysis**\n\nAnalyze student marks and averages.")
    col2.info("🏆 **Topper Analysis**\n\nFind the highest scoring students.")
    col3.info("📈 **Subject Analysis**\n\nCompare subject performance.")

    st.stop()

try:
    df = pd.read_csv(uploaded_file)

except Exception as e:
    st.error(f"Unable to read CSV file: {e}")
    st.stop()


# ----------------------------------
# VALIDATE DATA
# ----------------------------------

required_columns = ["name", "subject", "marks"]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(
        f"Missing required columns: {', '.join(missing_columns)}"
    )
    st.info("Your CSV must contain: name, subject, marks.")
    st.stop()

if df.empty:
    st.warning("The uploaded CSV contains no records.")
    st.stop()

df["marks"] = pd.to_numeric(df["marks"], errors="coerce")

if df["marks"].isna().any():
    st.warning("Some marks are missing or invalid. They will be excluded from calculations.")

valid_df = df.dropna(subset=["marks"]).copy()

if valid_df.empty:
    st.error("No valid marks are available for analysis.")
    st.stop()


# ----------------------------------
# DASHBOARD
# ----------------------------------

if selected == "Dashboard":

    st.subheader("📊 Academic Dashboard")

    total_students = valid_df["name"].nunique()
    total_subjects = valid_df["subject"].nunique()

    student_avg = valid_df.groupby("name")["marks"].mean()

    class_average = valid_df["marks"].mean()

    pass_count = (student_avg >= 40).sum()
    pass_percentage = (pass_count / total_students) * 100

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("👨‍🎓 Students", total_students)
    col2.metric("📚 Subjects", total_subjects)
    col3.metric("📈 Class Average", f"{class_average:.2f}")
    col4.metric("✅ Pass Rate", f"{pass_percentage:.1f}%")

    st.divider()

    st.subheader("📉 Subject Performance")

    subject_avg = valid_df.groupby("subject")["marks"].mean()

    fig, ax = plt.subplots(figsize=(9, 4))

    bars = ax.bar(
        subject_avg.index,
        subject_avg.values,
        color="#82A8D8",
        width=0.55
    )

    ax.set_ylabel("Average Marks")
    ax.set_ylim(0, max(100, subject_avg.max() * 1.15))
    ax.set_facecolor("#FFFFFF")
    fig.patch.set_facecolor("#FFFFFF")

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.bar_label(bars, fmt="%.1f", padding=3)

    plt.xticks(rotation=20)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.subheader("🏆 Top Performing Students")

    topper_data = (
        valid_df.groupby("name")["marks"]
        .mean()
        .sort_values(ascending=False)
        .head(5)
        .reset_index()
    )

    topper_data.columns = ["Student Name", "Average Marks"]

    st.dataframe(
        topper_data,
        use_container_width=True,
        hide_index=True
    )


# ----------------------------------
# RAW DATA
# ----------------------------------

elif selected == "Raw Data":

    st.subheader("📋 Student Raw Data")

    st.write("View all uploaded student records.")

    st.dataframe(
        valid_df,
        use_container_width=True,
        hide_index=True
    )

    st.caption(f"Total Records: {len(valid_df)}")

    csv = valid_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download CSV",
        csv,
        "student_data.csv",
        "text/csv"
    )


# ----------------------------------
# STUDENT RESULT
# ----------------------------------

elif selected == "Student Result":

    st.subheader("📊 Student Result Analysis")

    result = valid_df.groupby("name").agg(
        Total_Marks=("marks", "sum"),
        Average_Marks=("marks", "mean"),
        Subjects=("subject", "nunique")
    ).reset_index()

    result["Percentage"] = (
        result["Average_Marks"]
    ).round(2)

    result["Average_Marks"] = result["Average_Marks"].round(2)

    st.dataframe(
        result,
        use_container_width=True,
        hide_index=True
    )


# ----------------------------------
# TOPPER
# ----------------------------------

elif selected == "Topper":

    st.subheader("🏆 Topper Analysis")

    total = (
        valid_df.groupby("name")["marks"]
        .mean()
        .sort_values(ascending=False)
    )

    n = st.number_input(
        "How many toppers do you want?",
        min_value=1,
        max_value=len(total),
        value=min(3, len(total))
    )

    st.divider()

    top_students = total.head(int(n))

    for i, (name, marks) in enumerate(top_students.items()):

        if i == 0:
            st.success(f"🥇 {name} — {marks:.2f} Average Marks")

        elif i == 1:
            st.info(f"🥈 {name} — {marks:.2f} Average Marks")

        elif i == 2:
            st.warning(f"🥉 {name} — {marks:.2f} Average Marks")

        else:
            st.write(f"⭐ {name} — {marks:.2f} Average Marks")

    st.dataframe(
        top_students.reset_index(),
        use_container_width=True,
        hide_index=True
    )


# ----------------------------------
# SEARCH STUDENT
# ----------------------------------

elif selected == "Search Student":

    st.subheader("🔍 Search Student")

    search_name = st.text_input(
        "Enter Student Name",
        placeholder="Type student name..."
    )

    if search_name:

        filtered_df = valid_df[
            valid_df["name"].astype(str).str.contains(
                search_name,
                case=False,
                na=False
            )
        ]

        if not filtered_df.empty:

            st.success(f"Student records found: {len(filtered_df)}")

            st.dataframe(
                filtered_df,
                use_container_width=True,
                hide_index=True
            )

            total = filtered_df["marks"].sum()
            avg = filtered_df["marks"].mean()

            col1, col2 = st.columns(2)

            col1.metric("📚 Total Marks", f"{total:.2f}")
            col2.metric("📈 Average Marks", f"{avg:.2f}")

        else:
            st.error("❌ Student not found!")


# ----------------------------------
# SUBJECT ANALYSIS
# ----------------------------------

elif selected == "Subject Analysis":

    st.subheader("📚 Subject Wise Analysis")

    subject_avg = valid_df.groupby("subject")["marks"].mean()

    st.dataframe(
        subject_avg.reset_index(),
        use_container_width=True,
        hide_index=True
    )

    fig, ax = plt.subplots(figsize=(9, 4))

    ax.bar(
        subject_avg.index,
        subject_avg.values,
        color="#A58BD9"
    )

    ax.set_ylabel("Average Marks")
    ax.set_title("Subject Performance Comparison")
    ax.set_ylim(0, max(100, subject_avg.max() * 1.15))

    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    plt.xticks(rotation=20)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)


# ----------------------------------
# PASS / FAIL
# ----------------------------------

elif selected == "Pass/Fail":

    st.subheader("✅ Pass / Fail Analysis")

    pass_marks = st.slider(
        "Select Passing Marks",
        0, 100, 40
    )

    student_avg = valid_df.groupby("name")["marks"].mean()

    result = student_avg.reset_index()
    result.columns = ["Student Name", "Average Marks"]

    result["Result"] = result["Average Marks"].apply(
        lambda x: "Pass" if x >= pass_marks else "Fail"
    )

    st.dataframe(
        result,
        use_container_width=True,
        hide_index=True
    )

    counts = result["Result"].value_counts()

    col1, col2 = st.columns(2)

    col1.metric("✅ Passed", int(counts.get("Pass", 0)))
    col2.metric("❌ Failed", int(counts.get("Fail", 0)))

    fig, ax = plt.subplots(figsize=(5, 3))

    ax.pie(
        [
            counts.get("Pass", 0),
            counts.get("Fail", 0)
        ],
        labels=["Pass", "Fail"],
        colors=["#83C9A5", "#F19B9B"],
        autopct="%1.1f%%",
        startangle=90
    )

    fig.patch.set_facecolor("#FFFFFF")

    st.pyplot(fig)
    plt.close(fig)


# ----------------------------------
# PIVOT TABLE
# ----------------------------------

elif selected == "Pivot Table":
    pivot = df.pivot_table(values = "marks", index = "name", columns = "subject")

    st.subheader("Student vs Subject")
    st.dataframe(pivot)

    st.caption("Shows average marks for each student in each subject.")
