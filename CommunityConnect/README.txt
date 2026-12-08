COMMUNITYCONNECT - INTEGRATED PROJECT

WHAT THIS PROJECT DOES
CommunityConnect is now one Streamlit website. Users can move between these sections from the left menu:
1. Home - project introduction and problem summary.
2. Report a Problem - enter a community problem and request AI-style suggestions.
3. Explore Problems - view reports and add community suggestions.
4. AI Assistant - analyse a problem and view suggested actions.
5. Dashboard - view Pandas analytics, charts, filters and report details.

IMPORTANT: ALL SECTIONS USE THE SAME problems.csv FILE.
When a user submits a report, app.py saves it to problems.csv. The Explore page and Dashboard read that same file. There is no manual CSV download/upload step. The dashboard refreshes when the app reruns; use the browser refresh button if another visitor submits a report in a different session.

TECHNOLOGIES USED (COURSE SCOPE)
- Web Development: Streamlit web interface, HTML markup and CSS styling.
- AI: beginner rule-based keyword classification and suggested actions in ai_helper.py.
- Data Analytics: Pandas for reading, filtering, counting and preparing charts.
- Streamlit: single website, navigation, forms, tables, metrics and charts.

HOW TO RUN IN VS CODE
1. Extract CommunityConnect_Integrated.zip.
2. Open the CommunityConnect folder in VS Code.
3. Open Terminal > New Terminal.
4. Run:  pip install -r requirements.txt
5. Run:  streamlit run app.py
6. The website opens in your browser. If it does not open automatically, use: http://localhost:8501
7. Use the left menu to open Report a Problem, AI Assistant, Explore Problems and Dashboard.

HOW TO TEST THE AUTOMATIC UPDATE
1. Open Report a Problem.
2. Enter a title, category, location and description.
3. Click Get AI Help to view suggestions.
4. Click Submit Problem.
5. Open Explore Problems. Your new report should appear.
6. Open Dashboard. Total count and charts should include the new report.
7. Open problems.csv in the project folder to see that the record was saved.

DATA STORAGE AND IMPORTANT LIMITATIONS
- Reports and suggestions are stored in the local problems.csv file. This is a simple shared file for a classroom prototype, not a full multi-user database.
- When the same app is running on one computer/server, all visitors use the same CSV file. If another visitor submits a report, refresh the page to see the latest data.
- If you deploy this project to a hosting service, its local file may not be permanent after a restart or redeployment. Permanent multi-user storage normally needs a database, but no database has been added because you asked to stay within the taught course technologies.
- The AI assistant is a rule-based educational demonstration. It uses keywords and predefined suggestions; it is not a trained model or a generative AI API.
- problems.csv includes sample records for demonstration. Replace them with genuine project data only when available.

FILES
- app.py: main integrated Streamlit website.
- ai_helper.py: keyword-based AI demonstration.
- style.css: styling for the Streamlit website and optional HTML landing page.
- problems.csv: shared report data used by the website and dashboard.
- requirements.txt: required Python packages.
- PROJECT_REPORT.md: updated project report.
- index.html: optional HTML landing page with instructions and a link to the running Streamlit website.
