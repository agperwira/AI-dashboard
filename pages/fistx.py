import streamlit as st
import pandas as pd
import json
import os
from pathlib import Path
import matplotlib.pyplot as plt

from chart.sales import plot_sales_by_person, plot_sales_trend, plot_sales_status_distribution
from utils.ai_agent import call_ai_agent
import requests

# --- Proteksi login ---
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.error("⚠️ you must login first to access this page.")
    st.stop()

if "selected_module" not in st.session_state:
    st.session_state.selected_module = "CRM"

# --- CSS Style ---
st.markdown("""
<style>
body, .stApp {
    background-color: #121212;
    color: #f5f5f5;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

[data-testid="stSidebar"] { display:none; }
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }

.header {
    text-align: center;
    color: #ffffff;
    background: linear-gradient(90deg, #ff7a18, #af002d 85%);
    padding: 16px;
    border-radius: 10px;
    font-size: 22px;
    font-weight: bold;
    margin-bottom: 20px;
    box-shadow: 0px 3px 12px rgba(0,0,0,0.4);
}

/* Tombol umum */
.stButton > button {
    background: linear-gradient(135deg, #8d35d6, #5a0f9c);
    color: #fff;
    border: none;
    border-radius: 8px;
    padding: 12px 20px;
    font-weight: 600;
    font-size: 15px;
    box-shadow: 0px 3px 8px rgba(0,0,0,0.4);
    cursor: pointer;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #a64ce6, #6c12b8);
    transform: scale(1.03);
    transition: all 0.2s ease-in-out;
}
</style>
""", unsafe_allow_html=True)

# --- Back to dashboard ---
if st.button("⬅️ Back to Dashboard", key="back_btn"):
    st.switch_page("main.py")

# --- Header ---
st.markdown('<div class="header">FisTx</div>', unsafe_allow_html=True)

# --- Modul list ---
modules = ["CRM", "Sales", "Inventory", "Purchase", "Finance",
           "Payment", "Credit", "HR", "GA"]

st.subheader("Select Module")
selected_module = st.selectbox(
    "Select one module:",
    modules,
    index=modules.index(st.session_state.selected_module)
)
st.session_state.selected_module = selected_module

# --- Placeholder konten per modul ---
module_contents = {
    "Inventory": ["📦 Placeholder Inventory: Stok Barang", "📦 Placeholder Inventory: Riwayat Gudang"],
    "Purchase": ["🛒 Placeholder Purchase: Daftar Pembelian", "🛒 Placeholder Purchase: Supplier Management"],
    "Finance": ["💰 Placeholder Finance: Laporan Keuangan", "💰 Placeholder Finance: Arus Kas"],
    "Payment": ["💳 Placeholder Payment: Daftar Transaksi", "💳 Placeholder Payment: Status Pembayaran"],
    "Credit": ["🏦 Placeholder Credit: Limit Kredit", "🏦 Placeholder Credit: Riwayat Pinjaman"],
    "HR": ["👥 Placeholder HR: Data Karyawan", "👥 Placeholder HR: Absensi"],
    "GA": ["🏢 Placeholder GA: Fasilitas Kantor", "🏢 Placeholder GA: Maintenance"]
}

base_dir = Path(__file__).resolve().parent.parent
data_dir = base_dir / "data"
file_path = data_dir / "sales_orders_FisTx.json"

col1, col2 = st.columns([2, 1], gap="large")

with col1:
    st.subheader(f"Data Modul: {st.session_state.selected_module}")
    # SALES
    if st.session_state.selected_module == "Sales":
        if file_path.exists():
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    sales_data = json.load(f)
                    
                df_sales = pd.DataFrame([
                    {
                        "SO Number": so["name"],
                        "Customer": so["partner_id"]["name"],
                        "Date": so["date_order"],
                        "Salesperson": so["sales_person"],
                        "Amount": so["amount_total"],
                        "Status": so["state"]
                    }
                    for so in sales_data
                ])

                visual_options = ["Sales Data", "Sales Performance", "Sales Trend", "Distribusi Status Order"]
                selected_visual = st.selectbox("Select Visualization", visual_options)

                if selected_visual == "Sales Data":
                    st.dataframe(df_sales, use_container_width=True)
                elif selected_visual == "Sales Performance":
                    plot_sales_by_person(df_sales)
                elif selected_visual == "Sales Trend":
                    plot_sales_trend(df_sales)
                elif selected_visual == "Distribusi Status Order":
                    plot_sales_status_distribution(df_sales)
            except Exception as e:
                st.error(f"⚠️ Failed to load Sales data: {e}")
        else:
            st.error(f"❌ File {file_path} cannot be recognized")

    # CRM
    elif st.session_state.selected_module == "CRM":
        st.subheader("This is the CRM visualization")
    # INVENTORY
    elif st.session_state.selected_module == "Inventory":
        st.subheader("This is the Inventory visualization")
    # PURCHASE
    elif st.session_state.selected_module == "Purchase":
        st.subheader("This is the Purchase visualization")
    # FINANCE
    elif st.session_state.selected_module == "Finance":
        st.subheader("This is the Finance visualization")
    # PAYMENT
    elif st.session_state.selected_module == "Payment":
        st.subheader("This is the Payment visualization")
    # CREDIT
    elif st.session_state.selected_module == "Credit":
        st.subheader("This is the Credit visualization")
    # HR
    elif st.session_state.selected_module == "HR":
        st.subheader("This is the HR visualization")
    # GA
    elif st.session_state.selected_module == "GA":
        st.subheader("This is the GA visualization")

    else:
        for content in module_contents.get(
            st.session_state.selected_module,
            [f"📄 Content for {st.session_state.selected_module} is not available yet"]
        ):
            st.info(content)

    st.write("")
    if st.button("🚀 Run AI", use_container_width=True):
        st.success(f"AI running for module {st.session_state.selected_module}...")

with col2:
    st.subheader("AI Suggestion")
    st.markdown(f"""
    <div style="background:#222;padding:15px;border-radius:10px;
                box-shadow:0px 3px 8px rgba(0,0,0,0.5);margin-top:10px">
        <b>🤖 AI Suggestion:</b><br>
        Placeholder untuk modul <b>{st.session_state.selected_module}</b>
    </div>
    """, unsafe_allow_html=True)
    if st.session_state.selected_module == "Sales" and 'df_sales' in locals():
        if st.button("Get AI Insights on Sales Data", use_container_width=True):
            with st.spinner("Analyzing sales data with AI..."):
                ai_response = call_ai_agent(
                    prompt="Buatkan ringkasan insight dari data diatas",
                    dataframe=df_sales
                )
                if ai_response:
                    try:
                        ai_json = json.loads(ai_response)
                        insights = ai_json.get("insights", [])
                        recommendations = ai_json.get("recommendations", [])
                        
                        st.markdown("### Insights")
                        for idx, insight in enumerate(insights, 1):
                            st.markdown(f"{idx}. {insight}")
                        
                        st.markdown("### Recommendations")
                        for idx, rec in enumerate(recommendations, 1):
                            st.markdown(f"{idx}. {rec}")
                    except json.JSONDecodeError:
                        st.error("⚠️ Failed to parse AI response.")
                else:
                    st.error("⚠️ AI response is empty or an error occurred.")
    else:
        st.info("AI insights are available only for the Sales module with loaded data.")
