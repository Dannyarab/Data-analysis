import streamlit as st
import pandas as pd

# --- PAGE SET UP--#
st.set_page_config(page_title='Sales Dashboard', page_icon="💕")
st.title("Sales Dashboard")
Data = "store_sales_csv.csv"

# ------LOAD DATA---

YEAR =2023
CITIES = ['Tokyo','Yokohama','Osaka']

@st.cache_data
def load_data(Data):
    df = pd.read_csv(Data)
    df["date_of_sale"]=pd.to_datetime(df["date_of_sale"])
    df["month"]=df["date_of_sale"].dt.month
    df["year"]=df["date_of_sale"].dt.year
    return df



df=load_data(Data)
st.dataframe(df)

# CALCULATE TOTAL REVENUE FOR EACH CITY
# AND YEAR, THEN CALCULATE THE % CHANGE
city_revenues = (
df.groupby(["city","year"])["sales_amount"].sum().unstack().assign(change=lambda x: x.pct_change(axis=1)[YEAR]*100)
)
st.dataframe(city_revenues)# KEY METRICS---

#--KEY METRICS-----c
# DISPLAY EACH CITY AND DATA IN A SEPARATE COLUMN
left_colm, middle_col, right_col = st.columns(3)

# CITY 1 IN THE LEFT COLUMN
with left_colm:
    st.metric(
        label=CITIES[0],
        value=f"${city_revenues.loc[CITIES[0],YEAR]:,.2f}",
        delta=f"{city_revenues.loc[CITIES[0],'change']:.2f}% vs.Last Year",
    )

    # CITY 2 IN THE MIDDLE COLUMN

with middle_col:
    st.metric(
        label=CITIES[1],
        value=f"${city_revenues.loc[CITIES[1],YEAR]:,.2f}",
        delta=f"{city_revenues.loc[CITIES[1],'change']:.2f}% vs.Last Year",
    )

    # CITY 3 IN THE RIGHT COLUMN
with right_col:
    st.metric(
        label=CITIES[2],
        value=f"${city_revenues.loc[CITIES[2],YEAR]:,.2f}",
        delta=f"{city_revenues.loc[CITIES[2],'change']:.2f}% vs.Last Year",
    )

# SELECTION FIELDS----
# city and year selection

selected_city = st.selectbox('Select a city:',CITIES)
show_previous_year = st.toggle('Show Previous Year')
if show_previous_year:
    visualization_year = YEAR -1
else:
    visualization_year = YEAR
st.write(f""" Sales for {visualization_year}""")


# TABS FOR ANALYSIS TYPE
tab_month, tab_category = st.tabs(['Monthly Analysis','Category Analysis'])

# FILTER AND VISUALIZE DATE
with tab_month:
    filtered_df = (
        df.query('city == @selected_city & year == @visualization_year')
        .groupby('month',dropna=False, as_index=False)['sales_amount']
        .sum()
    )
    st.bar_chart(
        filtered_df.set_index('month')['sales_amount'],
    )

with tab_category:
    filtered_df = (
        df.query('city == @selected_city & year == @visualization_year')
        .groupby('product_category',dropna=False, as_index=False)['sales_amount']
        .sum()
    )
    st.bar_chart(
        filtered_df.set_index('product_category')['sales_amount'],
    )