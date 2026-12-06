import streamlit as st
import pandas as pd

st.title("Sahulat Data Cleaning Dashboard")

customers = pd.read_csv("cleaned_output/customers_cleaned.csv")
bookings = pd.read_csv("cleaned_output/bookings_cleaned.csv")
payments = pd.read_csv("cleaned_output/payments_cleaned.csv")

st.subheader("Data Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Customers", len(customers))
col2.metric("Bookings", len(bookings))
col3.metric("Payments", len(payments))

st.subheader("Customers Data")
st.dataframe(customers.head(10))

st.subheader("Bookings Data")
st.dataframe(bookings.head(10))

st.subheader("Payments Data")
st.dataframe(payments.head(10))

st.subheader("Cleaning Report")

with open("cleaned_output/cleaning_report.txt") as f:
    st.text(f.read())

    st.subheader("Data Visualizations")

import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.bar(["Customers", "Bookings", "Payments"],
       [len(customers), len(bookings), len(payments)])
ax.set_title("Data Records Comparison")
st.pyplot(fig)

fig, ax = plt.subplots()
ax.bar(["Customers", "Bookings"],
       [len(customers), len(bookings)])
ax.set_title("Customers and Bookings")
st.pyplot(fig)

fig, ax = plt.subplots()
ax.bar(["Payments"], [len(payments)])
ax.set_title("Payments Records")
st.pyplot(fig)