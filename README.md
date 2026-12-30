# SWYNEX Final Data Analytics Project
## Titanic Passenger Survival Analytics

**Internship task:** SWYNEX Data Analyst Internship — Task 4  
**Project type:** Exploratory data analysis and interactive dashboard  
**Tools:** Python, Pandas, Streamlit, Plotly

## 1. Project overview
This project studies passenger survival patterns in the Titanic passenger dataset. It combines data preparation, exploratory analysis, an interactive dashboard, and business-style observations in one reproducible case study.

## 2. Problem statement
The goal is to explore how passenger attributes such as sex, passenger class, age, and fare relate to survival outcomes. The dashboard allows a reviewer to filter the dataset and inspect key measures and visual patterns.

## 3. Dataset information
- **Dataset:** Titanic passenger dataset
- **Expected target column:** `Survived` (0 = did not survive; 1 = survived)
- **Recommended fields:** PassengerId, Survived, Pclass, Sex, Age, SibSp, Parch, Fare, Embarked
- **Source:** Add the exact source URL or provider you used here.
- **Rows / columns:** Add the counts from your actual cleaned CSV here.

Place the cleaned CSV at `data/titanic_cleaned.csv`. The CSV is intentionally not fabricated or included in this template. If your Task 1 cleaned file is elsewhere, copy that file into the `data` folder and rename it as above.

## 4. Data cleaning and preparation
The included `clean_data.py` script:
1. Reads a raw Titanic CSV supplied by you.
2. Standardizes common column names.
3. Removes duplicate rows.
4. Converts Age and Fare to numeric values and fills missing values with their median.
5. Standardizes Sex and Embarked text and fills missing categorical values with the mode.
6. Removes rows without a usable Survived value and saves `data/titanic_cleaned.csv`.

**Important:** Review the cleaning choices against your actual dataset and report the real missing-value and duplicate counts. Do not claim a cleaning step was performed unless you ran it.

## 5. Exploratory data analysis
Use your Task 2 EDA work and record the actual findings below:
- Survival distribution: [add counts and percentages]
- Survival by sex: [add observed comparison]
- Survival by passenger class: [add observed comparison]
- Age pattern: [add observed pattern]
- Fare pattern: [add observed pattern]
- Other useful observation: [add finding supported by your charts]

## 6. Interactive dashboard
The Streamlit dashboard includes:
- Passenger, survivor, non-survivor, and survival-rate KPIs
- Filters for sex, passenger class, and embarkation port (when those columns exist)
- Survival-rate comparisons by sex and class
- Age distribution and fare distribution charts
- Filtered data preview and CSV download

## 7. Key business-style insights
Complete these statements after inspecting your own results:
1. The group with the highest observed survival rate was **[group]**, at **[value]%**.
2. Survival varied by passenger class as follows: **[insert measured comparison]**.
3. The age distribution suggests **[insert evidence-based observation]**.
4. A practical takeaway from this historical dataset is **[carefully worded interpretation]**.

These are descriptive observations from a historical dataset, not proof of causation and not a prediction of current passenger outcomes.

## 8. How to run
### Windows PowerShell
```powershell
cd SWYNEX-Final-Data-Analytics-Project
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks activation, use:
```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

Upload your cleaned CSV in the dashboard sidebar, or save it as `data/titanic_cleaned.csv`.

To clean a raw CSV:
```powershell
python clean_data.py path\to\your_raw_titanic.csv
```

## 9. Project structure
```text
SWYNEX-Final-Data-Analytics-Project/
├── app.py
├── clean_data.py
├── requirements.txt
├── README.md
├── data/
│   └── README.md
└── screenshots/
    └── README.md
```

## 10. Limitations
The conclusions depend on the fields and quality of the supplied dataset. Missing values, sample composition, and historical context may affect interpretation. Correlation or group differences should not be described as causal effects.

## 11. Author
**Ravi E**  
Data Analyst Internship — SWYNEX Technologies  
Add your GitHub profile URL here.

## 12. Final review before submission
- [ ] Add your actual cleaned CSV to `data/titanic_cleaned.csv` (or confirm upload works).
- [ ] Run the dashboard and verify that charts and filters display records.
- [ ] Add actual EDA figures and findings; remove all bracketed placeholders.
- [ ] Add a real dashboard screenshot to `screenshots/`.
- [ ] Add the dataset source URL.
- [ ] Push the project to a public GitHub repository.
- [ ] Publish a LinkedIn explanation post and copy its public URL.
- [ ] Test both links in an incognito/private browser window.
