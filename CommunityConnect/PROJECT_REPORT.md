# CommunityConnect - Project Report

## 1. Project Title
CommunityConnect: A Platform for Reporting Societal Problems, Sharing Solutions and Viewing Analytics

## 2. Problem Statement
Communities face local challenges such as garbage accumulation, water leakage, damaged roads, streetlight failures and pollution. People need a simple place to report these issues, share possible solutions and understand the reported problems through basic data analytics.

## 3. Project Objective
To develop a beginner-level website where users can report community problems, receive rule-based AI suggestions, explore reports, add community suggestions and view an analytics dashboard that reads the same data file.

## 4. Main Features
1. Home page with project introduction and summary metrics.
2. Report a problem with title, category, location and description.
3. AI-style analysis suggests a category and possible actions before submission.
4. Explore all submitted problems.
5. Add community suggestions to each problem.
6. Store reports and suggestions in one shared `problems.csv` file.
7. Dashboard automatically reads the shared CSV file and displays metrics, charts, filters and report details.
8. Download all or filtered reports as CSV.

## 5. Technologies Used
- Web Development: Streamlit web interface with HTML markup and CSS styling.
- AI demonstration: Python keyword-based classification and predefined suggestions.
- Data Analytics: Pandas for reading, filtering, counting and preparing chart data.
- Streamlit: website navigation, forms, tables, metrics and charts.

Only the technologies within the course areas were used. No external database, Power BI, Flask or paid AI API is required.

## 6. Project Workflow
1. A user starts the CommunityConnect Streamlit website.
2. The user opens Report a Problem and enters the problem details.
3. The user can click Get AI Help to see a suggested category and possible actions.
4. On submission, the report is saved to `problems.csv`.
5. Explore Problems reads the same CSV file and displays the report.
6. Other visitors can add suggestions; those suggestions are saved in the same CSV file.
7. Dashboard reads the same CSV file and updates its metrics and charts after the app reruns.

## 7. How to Run
1. Extract the project ZIP and open the `CommunityConnect` folder in VS Code.
2. Open a new terminal in VS Code.
3. Install packages: `pip install -r requirements.txt`
4. Start the website: `streamlit run app.py`
5. Open `http://localhost:8501` if the browser does not open automatically.

## 8. Sample Test Cases
| Test | Input / Action | Expected Result |
|---|---|---|
| Report problem | Submit a garbage problem | The report is saved in `problems.csv` |
| AI help | Describe a water leakage issue | Water category and possible actions are shown |
| Explore | Open Explore Problems | The newly submitted report is visible |
| Suggestion | Add a suggestion to a report | The suggestion appears under that report and is saved |
| Dashboard | Open Dashboard after submitting | Total count, category chart and location chart include the new report |
| Filter | Select a category or location | Metrics, charts and table show matching records |
| CSV export | Download reports | A CSV file is downloaded |

## 9. Data Sharing and Limitations
- All sections in the running app use the same local `problems.csv` file. There is no manual download and upload between the report page and dashboard.
- The app reruns after a submission, so the current visitor sees updated dashboard data. Another visitor may need to refresh their page to see a report submitted in a different session.
- CSV storage is suitable for a small classroom prototype. It is not a full database and is not designed for heavy simultaneous editing.
- On some hosting services, local files may not remain permanent after a restart or redeployment. Permanent cloud storage normally requires an approved database, which is outside this project's selected technology scope.
- The AI assistant is a rule-based educational demonstration using keyword matching and predefined suggestions. It is not a trained machine-learning model or a generative AI service.
- The included CSV contains sample records for demonstration and should not be presented as real collected community data.

## 10. Future Enhancements
- Add persistent shared storage if an additional database technology is approved by the course instructor.
- Add verified problem status updates and more detailed analytics.
- Improve the AI classification rules using more examples from genuine community reports.

## 11. Conclusion
CommunityConnect combines web development, an introductory AI demonstration, Pandas data analytics and Streamlit in one website. Users can report problems, receive suggestions, explore reports, collaborate and view dashboard analytics based on the same shared CSV file.

## 12. Group Details
- University: Sai University
- Course: CDS208 - Emerging Tools and Applications
- Project group members: [Add all group member names]
- Faculty guide: [Add faculty name]
- Submission date: [Add submission date]

Before submission, run the application, test each feature and add screenshots of your own results. Update the group details above.
