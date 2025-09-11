import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

def plot_sales_by_person(df_sales):
    sales_by_person = df_sales.groupby("Salesperson")["Amount"].sum()
    fig1, ax1 = plt.subplots()
    sales_by_person.plot(kind="bar", ax=ax1)
    ax1.set_ylabel("Total Amount")
    ax1.set_xlabel("Salesperson")
    ax1.set_title("Performa Sales")
    st.pyplot(fig1)

    return fig1, ax1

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

def plot_sales_status_distribution(df_sales):
    status_count = df_sales["Status"].value_counts()
    fig3, ax3 = plt.subplots()
    ax3.pie(status_count, labels=status_count.index, autopct="%1.1f%%", startangle=90)
    ax3.set_title("Distribusi Status Order")
    st.pyplot(fig3)

    return fig3, ax3