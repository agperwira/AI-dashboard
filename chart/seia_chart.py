import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
import seaborn as sns

# CRM Functions Visualization
def plot_sales_by_person(df_sales):
    sales_by_person = df_sales.groupby("Salesperson")["Amount"].sum()
    fig1, ax1 = plt.subplots()
    sales_by_person.plot(kind="bar", ax=ax1)
    ax1.set_ylabel("Total Amount")
    ax1.set_xlabel("Salesperson")
    ax1.set_title("Performa Sales")
    st.pyplot(fig1)

    return fig1, ax1

# HR Functions Visualization
def plot_sales_trend(df_sales):
    pass

# GA Functions Visualization
def plot_sales_status_distribution(df_sales):
    sales_status = df_sales["Status"].value_counts()
    fig3, ax3 = plt.subplots()
    sales_status.plot(kind="pie", ax=ax3, autopct='%1.1f%%')
    ax3.set_ylabel("Sales Status")
    ax3.set_title("Sales Status Distribution")
    st.pyplot(fig3)

    return fig3, ax3

def plot_sales_trend(df_sales):
    df_sales["Date"] = pd.to_datetime(df_sales["Date"], errors="coerce")
    sales_by_date = df_sales.groupby("Date")["Amount"].sum()
    fig2, ax2 = plt.subplots()
    sales_by_date.plot(kind="line", marker="o", ax=ax2)
    ax2.set_ylabel("Total Amount")
    ax2.set_xlabel("Date")
    ax2.set_title("Sales Trend")
    st.pyplot(fig2)

    return fig2, ax2
