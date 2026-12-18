import streamlit as st
import pandas as pd

data = pd.read_csv("startup_data.csv")

def show_funding_table(table_data):
    display_data = table_data.copy()

    display_data["Funding_Cr"] = (
        display_data["Funding_Cr"].astype(str) + " Crores"
    )

    columns = [col for col in display_data.columns if col != "Funding_Cr"]
    columns.append("Funding_Cr")

    display_data = display_data[columns]

    st.dataframe(display_data, hide_index=True, width="stretch")

st.set_page_config(
    page_title="Startup Funding Analyzer",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Startup Funding Mini Analyzer")

st.write(
    "Analyze startup funding, compare industries "
    "and explore startup data."
)

st.divider()

st.write("Welcome to my Startup Funding Dashboard!")

total_startups = len(data)

total_funding = data["Funding_Cr"].sum()

total_industries = data["Industry"].nunique()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Startups", total_startups)

with col2:
    st.metric("Total Funding", str(total_funding) + " Crores")
st.subheader("Industry-wise Startup Funding")

with col3:
    st.metric("Total Industries", total_industries)

industry_funding = data.groupby("Industry")["Funding_Cr"].sum()

st.bar_chart(industry_funding)  

st.subheader("Top 5 Funded Startups")

top_startups = data.nlargest(5, "Funding_Cr").copy()


show_funding_table(top_startups)

st.subheader("Filter Startups by Industry")

industries = ["All"] + sorted(data["Industry"].unique())

selected_industry = st.selectbox(
    "Select Industry",
    industries
)

if selected_industry == "All":
    filtered_data = data
else:
    filtered_data = data[data["Industry"] == selected_industry]

show_funding_table(filtered_data)

st.subheader("Complete Startup Funding Data")

show_funding_table(data)

st.subheader("City-wise Startup Funding")

city_funding = data.groupby("City")["Funding_Cr"].sum()

st.bar_chart(city_funding)

highest_city = city_funding.idxmax()

highest_funding = city_funding.max()

st.success(
    f"Highest Funding City: {highest_city} "
    f"({highest_funding} Crores)"
)

st.subheader("Search Startup")

search_name = st.text_input("Enter Startup Name")

if search_name:
    search_result = data[
        data["Startup_Name"].str.contains(
            search_name, case=False, na=False
        )
    ]

    if not search_result.empty:
        show_funding_table(search_result)
    else:
        st.warning("No Startup Found!")

    st.divider()

st.subheader("About This Project")

st.write("""
Startup Funding Mini Analyzer is a Python-based
data analysis project.

It helps users analyze startup funding records,
compare industries and cities, and explore
the top funded startups.

This project uses Python, Pandas and Streamlit.
""")