
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Titanic Passenger Survival Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("Titanic Passenger Survival Analytics")
st.markdown(
    "An interactive case study exploring passenger "
    "survival patterns using data analytics."
)

# ==================================================
# DATA LOADING
# ==================================================

DATA_PATH = Path("data") / "titanic_cleaned.csv"


@st.cache_data
def load_data(file):
    # Read CSV
    data = pd.read_csv(file)

    # Remove duplicate column names
    data = data.loc[:, ~data.columns.duplicated()].copy()

    # Normalize column names
    data.columns = [
        str(col).strip().lower().replace(" ", "_")
        for col in data.columns
    ]

    # Remove duplicates again after normalization
    data = data.loc[:, ~data.columns.duplicated()].copy()

    # Numeric columns
    numeric_columns = [
        "passengerid",
        "survived",
        "pclass",
        "age",
        "sibsp",
        "parch",
        "fare"
    ]

    for col in numeric_columns:
        if col in data.columns:
            # Select one-dimensional Series safely
            series = data.loc[:, col]

            if isinstance(series, pd.DataFrame):
                series = series.iloc[:, 0]

            data[col] = pd.to_numeric(
                series,
                errors="coerce"
            )

    # Text columns
    for col in ["sex", "embarked"]:
        if col in data.columns:
            series = data.loc[:, col]

            if isinstance(series, pd.DataFrame):
                series = series.iloc[:, 0]

            data[col] = (
                series.astype("string")
                .str.strip()
                .str.title()
            )

    # Required column validation
    if "survived" not in data.columns:
        raise ValueError(
            "Required column 'Survived' is missing. "
            f"Available columns: {data.columns.tolist()}"
        )

    # Remove invalid survival records
    data = data.dropna(subset=["survived"]).copy()

    data = data[
        data["survived"].isin([0, 1])
    ].copy()

    if data.empty:
        raise ValueError(
            "No valid passenger records found."
        )

    return data


# ==================================================
# DATASET UPLOAD
# ==================================================

st.sidebar.header("Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload Titanic CSV",
    type=["csv"]
)

try:
    if uploaded_file is not None:
        df = load_data(uploaded_file)
        st.sidebar.success("Uploaded dataset loaded.")

    elif DATA_PATH.exists():
        df = load_data(DATA_PATH)
        st.sidebar.success("Project dataset loaded.")

    else:
        st.warning(
            "Please upload titanic_cleaned.csv "
            "using the sidebar."
        )
        st.stop()

except Exception as error:
    st.error(f"Dataset validation failed: {error}")
    st.stop()


# ==================================================
# SIDEBAR FILTERS
# ==================================================

st.sidebar.header("Dashboard Filters")

filtered_df = df.copy()

if "sex" in filtered_df.columns:
    sex_options = sorted(
        filtered_df["sex"].dropna().unique().tolist()
    )

    selected_sex = st.sidebar.multiselect(
        "Gender",
        sex_options,
        default=sex_options
    )

    filtered_df = filtered_df[
        filtered_df["sex"].isin(selected_sex)
    ]

if "pclass" in filtered_df.columns:
    class_options = sorted(
        filtered_df["pclass"].dropna().unique().tolist()
    )

    selected_class = st.sidebar.multiselect(
        "Passenger Class",
        class_options,
        default=class_options
    )

    filtered_df = filtered_df[
        filtered_df["pclass"].isin(selected_class)
    ]

if "embarked" in filtered_df.columns:
    embarked_options = sorted(
        filtered_df["embarked"].dropna().unique().tolist()
    )

    selected_embarked = st.sidebar.multiselect(
        "Embarkation Port",
        embarked_options,
        default=embarked_options
    )

    filtered_df = filtered_df[
        filtered_df["embarked"].isin(selected_embarked)
    ]

if filtered_df.empty:
    st.warning("No records match the selected filters.")
    st.stop()


# ==================================================
# KPI METRICS
# ==================================================

total_passengers = len(filtered_df)

survived_count = int(
    (filtered_df["survived"] == 1).sum()
)

not_survived_count = int(
    (filtered_df["survived"] == 0).sum()
)

survival_rate = (
    survived_count / total_passengers * 100
)

average_age = (
    filtered_df["age"].mean()
    if "age" in filtered_df.columns else None
)

average_fare = (
    filtered_df["fare"].mean()
    if "fare" in filtered_df.columns else None
)

st.divider()
st.subheader("Passenger Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Passengers",
    f"{total_passengers:,}"
)

col2.metric(
    "Survived",
    f"{survived_count:,}"
)

col3.metric(
    "Did Not Survive",
    f"{not_survived_count:,}"
)

col4.metric(
    "Survival Rate",
    f"{survival_rate:.2f}%"
)

col5, col6 = st.columns(2)

col5.metric(
    "Average Age",
    f"{average_age:.1f}"
    if average_age is not None and pd.notna(average_age)
    else "N/A"
)

col6.metric(
    "Average Fare",
    f"{average_fare:.2f}"
    if average_fare is not None and pd.notna(average_fare)
    else "N/A"
)


# ==================================================
# SURVIVAL DISTRIBUTION
# ==================================================

st.divider()
st.subheader("Passenger Survival Distribution")

survival_data = pd.DataFrame({
    "Status": ["Survived", "Did Not Survive"],
    "Passengers": [
        survived_count,
        not_survived_count
    ]
})

fig_survival = px.pie(
    survival_data,
    names="Status",
    values="Passengers",
    hole=0.45,
    title="Survival Distribution"
)

st.plotly_chart(
    fig_survival,
    use_container_width=True
)


# ==================================================
# GENDER ANALYSIS
# ==================================================

if "sex" in filtered_df.columns:

    st.divider()
    st.subheader("Survival by Gender")

    gender_data = (
        filtered_df.groupby(["sex", "survived"])
        .size()
        .reset_index(name="passengers")
    )

    gender_data["status"] = gender_data["survived"].map({
        0: "Did Not Survive",
        1: "Survived"
    })

    fig_gender = px.bar(
        gender_data,
        x="sex",
        y="passengers",
        color="status",
        barmode="group",
        title="Passenger Survival by Gender",
        labels={
            "sex": "Gender",
            "passengers": "Passengers",
            "status": "Survival Status"
        }
    )

    st.plotly_chart(
        fig_gender,
        use_container_width=True
    )


# ==================================================
# PASSENGER CLASS ANALYSIS
# ==================================================

if "pclass" in filtered_df.columns:

    st.divider()
    st.subheader("Survival by Passenger Class")

    class_data = (
        filtered_df.groupby(["pclass", "survived"])
        .size()
        .reset_index(name="passengers")
    )

    class_data["status"] = class_data["survived"].map({
        0: "Did Not Survive",
        1: "Survived"
    })

    fig_class = px.bar(
        class_data,
        x="pclass",
        y="passengers",
        color="status",
        barmode="group",
        title="Survival by Passenger Class",
        labels={
            "pclass": "Passenger Class",
            "passengers": "Passengers",
            "status": "Survival Status"
        }
    )

    st.plotly_chart(
        fig_class,
        use_container_width=True
    )


# ==================================================
# AGE DISTRIBUTION
# ==================================================

if "age" in filtered_df.columns:

    st.divider()
    st.subheader("Passenger Age Distribution")

    age_data = filtered_df.dropna(
        subset=["age"]
    )

    if not age_data.empty:

        fig_age = px.histogram(
            age_data,
            x="age",
            color="survived",
            nbins=30,
            title="Age Distribution by Survival",
            labels={
                "age": "Passenger Age",
                "survived": "Survival Status"
            }
        )

        st.plotly_chart(
            fig_age,
            use_container_width=True
        )

    else:
        st.info("No valid age records available.")


# ==================================================
# FARE ANALYSIS
# ==================================================

if "fare" in filtered_df.columns:

    st.divider()
    st.subheader("Passenger Fare Analysis")

    fare_data = filtered_df.dropna(
        subset=["fare"]
    )

    if not fare_data.empty:

        fig_fare = px.box(
            fare_data,
            x="survived",
            y="fare",
            color="survived",
            title="Fare Distribution by Survival",
            labels={
                "survived": "Survival Status",
                "fare": "Ticket Fare"
            }
        )

        st.plotly_chart(
            fig_fare,
            use_container_width=True
        )

    else:
        st.info("No valid fare records available.")


# ==================================================
# DATA TABLE
# ==================================================

st.divider()
st.subheader("Passenger Dataset")

st.write(
    f"Showing {len(filtered_df):,} passenger records."
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)


# ==================================================
# DOWNLOAD DATA
# ==================================================

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Filtered Dataset",
    data=csv_data,
    file_name="titanic_filtered_data.csv",
    mime="text/csv"
)


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "Titanic Passenger Survival Analytics | "
    "SWYNEX Technologies | Data Analytics Internship"
)
