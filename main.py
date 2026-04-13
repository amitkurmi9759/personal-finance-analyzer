import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("AI Powered Personal Finance Analyzer")

# -------------------------
# Load Dataset
# -------------------------
df = pd.read_csv(r"C:\Users\AmitGangwar\Downloads\personal_finance_1000_rows.csv")

df["Date"] = pd.to_datetime(df["Date"])

# -------------------------
# Filters
# -------------------------
st.sidebar.header("Filters")

start_date = st.sidebar.date_input("Start Date", df["Date"].min())
end_date = st.sidebar.date_input("End Date", df["Date"].max())

filtered_df = df[(df["Date"] >= pd.to_datetime(start_date)) &
                 (df["Date"] <= pd.to_datetime(end_date))]

type_filter = st.sidebar.selectbox(
    "Transaction Type",
    ["All","Income","Expense"]
)

if type_filter != "All":
    filtered_df = filtered_df[filtered_df["Type"] == type_filter]

category_filter = st.sidebar.multiselect(
    "Category",
    filtered_df["Category"].unique()
)

if category_filter:
    filtered_df = filtered_df[filtered_df["Category"].isin(category_filter)]

# -------------------------
# Dataset Preview
# -------------------------
st.subheader("Filtered Dataset")
st.write(filtered_df.head())

# -------------------------
# Financial Summary
# -------------------------
income = filtered_df[filtered_df["Type"]=="Income"]["Amount"].sum()
expense = filtered_df[filtered_df["Type"]=="Expense"]["Amount"].sum()

st.subheader("Financial Summary")

st.write("Total Income:", income)
st.write("Total Expense:", expense)
st.write("Savings:", income-expense)

# -------------------------
# Financial Health Score
# -------------------------
st.subheader("Financial Health Score")

if income == 0:
    score = 0
else:
    savings_ratio = (income-expense)/income

    if savings_ratio > 0.4:
        score = 90
    elif savings_ratio > 0.2:
        score = 70
    elif savings_ratio > 0:
        score = 50
    else:
        score = 20

st.write("Score:",score,"/100")

# -------------------------
# Spending Behaviour
# -------------------------
st.subheader("Spending Behaviour")

if income == 0:
    behaviour = "Unknown"
else:
    ratio = expense/income

    if ratio < 0.5:
        behaviour = "Saver"
    elif ratio < 0.8:
        behaviour = "Balanced Spender"
    else:
        behaviour = "Overspender"

st.write("User Behaviour:",behaviour)

# -------------------------
# Expense by Category
# -------------------------
expense_df = filtered_df[filtered_df["Type"]=="Expense"]

summary = expense_df.groupby("Category")["Amount"].sum()

st.subheader("Expense by Category")

fig, ax = plt.subplots()

summary.plot(kind="bar", ax=ax)

st.pyplot(fig)

# -------------------------
# Pie Chart
# -------------------------
st.subheader("Expense Distribution")

fig2, ax2 = plt.subplots()

summary.plot(kind="pie", autopct="%1.1f%%", ax=ax2)

st.pyplot(fig2)

# -------------------------
# Monthly Analysis
# -------------------------
filtered_df["Month"] = filtered_df["Date"].dt.month

monthly = filtered_df.groupby("Month")["Amount"].sum()

st.subheader("Monthly Spending Trend")

fig3, ax3 = plt.subplots()

monthly.plot(kind="line", marker="o", ax=ax3)

st.pyplot(fig3)

# -------------------------
# Unusual Spending Detection
# -------------------------
st.subheader("Unusual Spending Detection")

threshold = filtered_df["Amount"].mean()*2

high_expense = filtered_df[filtered_df["Amount"]>threshold]

if not high_expense.empty:
    st.write(high_expense.head())
else:
    st.write("No unusual transactions detected")

# -------------------------
# AI Advice
# -------------------------
st.subheader("AI Financial Advice")

if expense > income:
    st.error("Warning: Expenses are higher than income")

elif expense > income*0.7:
    st.warning("Try reducing unnecessary spending")

else:
    st.success("Financial condition is good")

# -------------------------
# NLP Description Analyzer
# -------------------------
st.subheader("Expense Description Analyzer")

desc = st.text_input("Enter expense description")

def detect_category(text):

    text = text.lower()

    if "food" in text or "grocery" in text:
        return "Food"

    elif "uber" in text or "bus" in text:
        return "Transport"

    elif "bill" in text or "electricity" in text:
        return "Bills"

    elif "movie" in text or "game" in text:
        return "Entertainment"

    else:
        return "Other"

if desc:
    st.write("Predicted Category:", detect_category(desc))

