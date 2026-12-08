
import streamlit as st
import pandas as pd
import os
from datetime import datetime
from ai_helper import analyze_problem

st.set_page_config(
    page_title="CommunityConnect",
    page_icon="🌱",
    layout="wide"
)

DATA_FILE = "problems.csv"

columns = [
    "id", "title", "category", "location",
    "description", "status", "suggestions", "created_at"
]


# Load CSS design
if os.path.exists("style.css"):
    with open("style.css", "r") as f:
        st.markdown(
            "<style>" + f.read() + "</style>",
            unsafe_allow_html=True
        )


# Create CSV if it does not exist
if not os.path.exists(DATA_FILE):
    pd.DataFrame(columns=columns).to_csv(DATA_FILE, index=False)


# Read problem data
def load_data():
    data = pd.read_csv(DATA_FILE, keep_default_na=False)

    for col in columns:
        if col not in data.columns:
            data[col] = ""

    return data[columns]


# Save problem data
def save_data(data):
    data.to_csv(DATA_FILE, index=False)


data = load_data()

st.title("🌱 CommunityConnect")
st.write("Together, We Can Solve Community Problems")

page = st.sidebar.radio(
    "Choose a Page",
    [
        "Home",
        "Report a Problem",
        "Explore Problems",
        "AI Assistant",
        "Dashboard"
    ]
)


# HOME PAGE
if page == "Home":

    st.header("Welcome to CommunityConnect")

    st.write(
        "CommunityConnect helps people report local problems, "
        "get AI suggestions and find possible solutions."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Problems", len(data))
    col2.metric(
        "Pending",
        len(data[data["status"] == "Pending"])
    )
    col3.metric(
        "Resolved",
        len(data[data["status"] == "Resolved"])
    )

    st.subheader("How It Works")

    st.write("1. Report a community problem.")
    st.write("2. Get suggestions from the AI Assistant.")
    st.write("3. Explore problems reported by others.")
    st.write("4. View statistics in the dashboard.")


# REPORT PROBLEM PAGE
elif page == "Report a Problem":

    st.header("Report a Community Problem")

    with st.form("report_form"):

        title = st.text_input("Problem Title")

        category = st.selectbox(
            "Category",
            [
                "Garbage",
                "Water",
                "Road",
                "Electricity",
                "Pollution",
                "Other"
            ]
        )

        location = st.text_input("Location")

        description = st.text_area("Describe the Problem")

        submit = st.form_submit_button("Submit Problem")

        if submit:

            if title.strip() and location.strip() and description.strip():

                data = load_data()

                if data.empty:
                    new_id = 1
                else:
                    new_id = pd.to_numeric(
                        data["id"], errors="coerce"
                    ).fillna(0).max() + 1

                new_problem = {
                    "id": int(new_id),
                    "title": title,
                    "category": category,
                    "location": location,
                    "description": description,
                    "status": "Pending",
                    "suggestions": "",
                    "created_at": datetime.now().strftime(
                        "%Y-%m-%d %H:%M"
                    )
                }

                data = pd.concat(
                    [data, pd.DataFrame([new_problem])],
                    ignore_index=True
                )

                save_data(data)

                st.success("Problem submitted successfully!")
                st.rerun()

            else:
                st.warning("Please fill in all the details.")


# EXPLORE PROBLEMS PAGE
elif page == "Explore Problems":

    st.header("Explore Community Problems")

    data = load_data()

    if data.empty:
        st.info("No problems reported yet.")

    else:
        for index, problem in data.iterrows():

            with st.expander(problem["title"]):

                st.write("Category:", problem["category"])
                st.write("Location:", problem["location"])
                st.write("Description:", problem["description"])
                st.write("Status:", problem["status"])

                st.write("Community Suggestions:")

                suggestions = str(
                    problem["suggestions"]
                ).split("|")

                for item in suggestions:
                    if item.strip():
                        st.write("- " + item)

                with st.form("suggestion_" + str(problem["id"])):

                    suggestion = st.text_input(
                        "Enter your suggestion"
                    )

                    add = st.form_submit_button("Add Suggestion")

                    if add:

                        if suggestion.strip():

                            latest = load_data()

                            row = latest.index[
                                latest["id"].astype(str)
                                == str(problem["id"])
                            ]

                            if len(row) > 0:

                                old = latest.loc[
                                    row[0], "suggestions"
                                ]

                                if old:
                                    latest.loc[
                                        row[0], "suggestions"
                                    ] = old + "|" + suggestion
                                else:
                                    latest.loc[
                                        row[0], "suggestions"
                                    ] = suggestion

                                save_data(latest)

                                st.success("Suggestion added!")
                                st.rerun()

                        else:
                            st.warning("Enter a suggestion.")


# AI ASSISTANT PAGE
elif page == "AI Assistant":

    st.header("AI Assistant")

    st.write(
        "Enter a community problem to get possible solutions."
    )

    problem = st.text_area("Describe your problem")

    if st.button("Analyze Problem"):

        if problem.strip():

            category, solutions = analyze_problem(problem)

            st.success("Suggested Category: " + category)

            st.subheader("Possible Solutions")

            for solution in solutions:
                st.write("• " + solution)

        else:
            st.warning("Please enter a problem.")


# DASHBOARD PAGE
elif page == "Dashboard":

    st.header("Community Data Analytics Dashboard")

    data = load_data()

    if data.empty:

        st.info("No problem data available.")

    else:

        category = st.selectbox(
            "Select Category",
            ["All"] + sorted(data["category"].unique().tolist())
        )

        if category != "All":
            filtered = data[data["category"] == category]
        else:
            filtered = data.copy()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Problems", len(filtered))

        col2.metric(
            "Pending Problems",
            len(filtered[filtered["status"] == "Pending"])
        )

        col3.metric(
            "Resolved Problems",
            len(filtered[filtered["status"] == "Resolved"])
        )

        st.subheader("Problems by Category")
        st.bar_chart(filtered["category"].value_counts())

        st.subheader("Problems by Location")
        st.bar_chart(filtered["location"].value_counts())

        st.subheader("All Reported Problems")
        st.dataframe(filtered, use_container_width=True)

        st.download_button(
            "Download Problems CSV",
            data=filtered.to_csv(index=False),
            file_name="community_problems.csv",
            mime="text/csv"
        )
