import os
from datetime import datetime

import pandas as pd
import streamlit as st

from ai_helper import analyze_problem

st.set_page_config(
    page_title="CommunityConnect",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_FILE = "problems.csv"
COLUMNS = [
    "id", "title", "category", "location", "description",
    "status", "suggestions", "created_at"
]

# Load the website design from the CSS file.
def load_css():
    if os.path.exists("style.css"):
        with open("style.css", "r", encoding="utf-8") as css_file:
            st.markdown("<style>" + css_file.read() + "</style>", unsafe_allow_html=True)


def create_sample_data():
    sample_rows = [
        [1, "Garbage near college", "Garbage", "Chennai", "Waste is collecting near the college entrance.", "Pending", "Place covered bins|Arrange daily collection", "2026-12-01"],
        [2, "Water leakage in street", "Water", "Tambaram", "A water pipe is leaking and water is being wasted.", "Pending", "Inform the water department", "2026-12-02"],
        [3, "Damaged road", "Road", "Chengalpattu", "A road has potholes that make travel difficult.", "Resolved", "Request road inspection", "2026-12-02"],
        [4, "Street light not working", "Electricity", "Chennai", "The streetlight is not working at night.", "Pending", "Replace the faulty bulb", "2026-12-03"],
        [5, "Air pollution", "Pollution", "Tambaram", "Smoke from nearby activity is affecting the area.", "Resolved", "Report the source of smoke", "2026-12-04"],
        [6, "Garbage near school", "Garbage", "Chennai", "Garbage is not collected near the school.", "Pending", "Arrange regular collection", "2026-12-05"],
        [7, "Water shortage", "Water", "Chengalpattu", "Residents are not receiving enough water.", "Pending", "Check the water supply", "2026-12-06"],
        [8, "Road potholes", "Road", "Tambaram", "Several potholes are present on the main road.", "Resolved", "Repair the potholes", "2026-12-07"],
    ]
    return pd.DataFrame(sample_rows, columns=COLUMNS)


def load_data():
    if not os.path.exists(DATA_FILE):
        data = create_sample_data()
        data.to_csv(DATA_FILE, index=False)
        return data

    data = pd.read_csv(DATA_FILE, keep_default_na=False)

    # Upgrade the older sample CSV format automatically.
    for column in COLUMNS:
        if column not in data.columns:
            if column == "status":
                data[column] = "Pending"
            elif column == "suggestions":
                data[column] = ""
            elif column == "created_at":
                data[column] = datetime.now().strftime("%Y-%m-%d")
            elif column == "id":
                data[column] = range(1, len(data) + 1)
            else:
                data[column] = ""

    data = data[COLUMNS]
    data["id"] = pd.to_numeric(data["id"], errors="coerce").fillna(0).astype(int)
    return data


def save_data(data):
    data.to_csv(DATA_FILE, index=False)


load_css()
data = load_data()

# Website heading and navigation.
st.markdown(
    """
    <div class="hero-box">
      <p class="eyebrow">TOGETHER FOR A BETTER COMMUNITY</p>
      <h1>CommunityConnect</h1>
      <p>Turn local problems into community solutions. Report an issue, get helpful ideas,
      and explore community progress in one place.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.title("🌱 CommunityConnect")
st.sidebar.write("Navigate through the website")
page = st.sidebar.radio(
    "Open a section",
    ["Home", "Report a Problem", "Explore Problems", "AI Assistant", "Dashboard"],
)
st.sidebar.divider()
st.sidebar.caption("Web Development • AI • Data Analytics • Streamlit")

if page == "Home":
    st.subheader("Welcome to the community")
    st.write("CommunityConnect helps people report local challenges and work together on practical solutions.")
    total = len(data)
    pending = int((data["status"].str.lower() == "pending").sum())
    resolved = int((data["status"].str.lower() == "resolved").sum())
    first, second, third = st.columns(3)
    first.metric("Problems Reported", total)
    second.metric("Pending", pending)
    third.metric("Resolved", resolved)

    st.markdown("### How it works")
    a, b, c = st.columns(3)
    a.markdown("#### 1. Report\nDescribe a problem in your area.")
    b.markdown("#### 2. Get AI Help\nSee a suggested category and possible actions.")
    c.markdown("#### 3. Collaborate\nExplore reports and add community suggestions.")
    st.info("Choose **Report a Problem** in the left menu to submit a new report.")

elif page == "Report a Problem":
    st.subheader("Report a Community Problem")
    st.write("Enter the problem details. You can ask the assistant for suggestions before submitting.")

    title = st.text_input("Problem title", key="report_title", placeholder="Example: Garbage near college")
    category = st.selectbox("Category", ["Garbage", "Water", "Road", "Electricity", "Pollution", "Other"], key="report_category")
    location = st.text_input("Location", key="report_location", placeholder="Example: Chennai")
    description = st.text_area("Describe the problem", key="report_description", height=120)

    if st.button("Get AI Help", key="report_ai_button"):
        if description.strip():
            suggested_category, solutions = analyze_problem(description)
            st.session_state["report_ai_category"] = suggested_category
            st.session_state["report_ai_solutions"] = solutions
        else:
            st.warning("Please describe the problem first.")

    if "report_ai_solutions" in st.session_state:
        st.markdown("#### AI Assistant Suggestions")
        st.write("Suggested category:", st.session_state["report_ai_category"])
        for solution in st.session_state["report_ai_solutions"]:
            st.write("- " + solution)
        st.caption("This is a beginner rule-based AI demonstration using keyword matching.")

    if st.button("Submit Problem", type="primary", key="submit_problem_button"):
        if not title.strip() or not location.strip() or not description.strip():
            st.error("Please fill in the title, location and description.")
        else:
            next_id = int(data["id"].max()) + 1 if not data.empty else 1
            new_row = {
                "id": next_id,
                "title": title.strip(),
                "category": category,
                "location": location.strip(),
                "description": description.strip(),
                "status": "Pending",
                "suggestions": "",
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
            }
            updated_data = pd.concat([data, pd.DataFrame([new_row])], ignore_index=True)
            save_data(updated_data)
            st.session_state.pop("report_ai_category", None)
            st.session_state.pop("report_ai_solutions", None)
            st.success("Your problem was submitted. The Explore Problems page and Dashboard now use the updated data.")
            st.rerun()

elif page == "Explore Problems":
    st.subheader("Explore Community Problems")
    st.write("Read reports and add suggestions that may help the community.")
    if data.empty:
        st.info("No problems have been reported yet.")
    else:
        for _, problem in data.sort_values("id", ascending=False).iterrows():
            with st.expander(str(problem["title"]) + " — " + str(problem["location"])):
                st.write("**Category:**", problem["category"])
                st.write("**Location:**", problem["location"])
                st.write("**Description:**", problem["description"])
                st.write("**Status:**", problem["status"])
                st.write("**Community Suggestions:**")
                suggestion_list = [item for item in str(problem["suggestions"]).split("|") if item.strip()]
                if suggestion_list:
                    for suggestion in suggestion_list:
                        st.write("- " + suggestion)
                else:
                    st.caption("No suggestions yet.")

                with st.form("suggestion_form_" + str(int(problem["id"]))):
                    suggestion = st.text_input("Add your suggestion", key="suggestion_" + str(int(problem["id"])))
                    submitted = st.form_submit_button("Add Suggestion")
                    if submitted:
                        if suggestion.strip():
                            current_data = load_data()
                            row_index = current_data.index[current_data["id"] == int(problem["id"])].tolist()
                            if row_index:
                                old_value = str(current_data.loc[row_index[0], "suggestions"])
                                if old_value:
                                    current_data.loc[row_index[0], "suggestions"] = old_value + "|" + suggestion.strip()
                                else:
                                    current_data.loc[row_index[0], "suggestions"] = suggestion.strip()
                                save_data(current_data)
                                st.success("Suggestion added.")
                                st.rerun()
                        else:
                            st.warning("Please enter a suggestion.")

    st.download_button(
        "Download All Problems as CSV",
        data=load_data().to_csv(index=False).encode("utf-8"),
        file_name="community_problems.csv",
        mime="text/csv",
    )

elif page == "AI Assistant":
    st.subheader("Community Problem AI Assistant")
    st.write("Describe a societal problem to receive a suggested category and possible actions.")
    problem_text = st.text_area("Describe the problem", height=140, placeholder="Example: Garbage is not collected near our college.")
    if st.button("Analyze Problem", type="primary"):
        if problem_text.strip():
            suggested_category, solutions = analyze_problem(problem_text)
            st.success("Suggested category: " + suggested_category)
            st.markdown("#### Possible actions")
            for solution in solutions:
                st.write("- " + solution)
        else:
            st.warning("Please enter a problem first.")
    st.caption("Note: This course-level prototype uses keyword matching and predefined suggestions. It is not a connected generative AI service.")

elif page == "Dashboard":
    st.subheader("Community Data Analytics Dashboard")
    st.write("This dashboard reads the same problems.csv file used by the Report and Explore pages.")
    data = load_data()
    if data.empty:
        st.info("No data available. Submit a problem first.")
    else:
        category_options = ["All"] + sorted(data["category"].astype(str).unique().tolist())
        location_options = ["All"] + sorted(data["location"].astype(str).unique().tolist())
        left_filter, right_filter = st.columns(2)
        selected_category = left_filter.selectbox("Filter by category", category_options)
        selected_location = right_filter.selectbox("Filter by location", location_options)

        filtered = data.copy()
        if selected_category != "All":
            filtered = filtered[filtered["category"] == selected_category]
        if selected_location != "All":
            filtered = filtered[filtered["location"] == selected_location]

        total = len(filtered)
        pending = int((filtered["status"].str.lower() == "pending").sum())
        resolved = int((filtered["status"].str.lower() == "resolved").sum())
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Problems", total)
        col2.metric("Pending Problems", pending)
        col3.metric("Resolved Problems", resolved)

        chart_left, chart_right = st.columns(2)
        with chart_left:
            st.markdown("#### Problems by Category")
            st.bar_chart(filtered["category"].value_counts())
        with chart_right:
            st.markdown("#### Problems by Location")
            st.bar_chart(filtered["location"].value_counts())

        st.markdown("#### Problems by Status")
        st.bar_chart(filtered["status"].value_counts())
        st.markdown("#### Report Details")
        st.dataframe(filtered[["id", "title", "category", "location", "description", "status", "created_at"]], use_container_width=True, hide_index=True)
        st.download_button(
            "Download Filtered Data as CSV",
            data=filtered.to_csv(index=False).encode("utf-8"),
            file_name="communityconnect_filtered_problems.csv",
            mime="text/csv",
        )

st.divider()
st.caption("CommunityConnect | Small ideas can create meaningful change.")
