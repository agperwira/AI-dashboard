import streamlit as st
import pandas as pd
import json
import os
from pathlib import Path
import matplotlib.pyplot as plt


#import fuction
from data.load_data import load_data
from utils.ai_agent import call_ai_agent
# from chart.seia_chart import plot_sales_by_person, plot_sales_trend, plot_sales_status_distribution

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
seia_dir = data_dir / "seia"

col1, col2 = st.columns([2, 1], gap="large")

with col1:
    st.subheader(f"Data Modul: {st.session_state.selected_module}")
    # SALES
    if st.session_state.selected_module == "Sales":
        file_path = seia_dir / "sale.json"

        if file_path.exists():
            try:
                sales_data = load_data(file_path)

                df_sales = pd.DataFrame([
                    {
                        "SO Number": so["name"],
                        "Customer": so["partner_id"]["name"],
                        "Date": so["date_order"],
                        "Amount": so["amount_total"],
                        "Status": so["state"]
                    }
                    for so in sales_data
                ])
                
                visual_options = ["Data Sales", "Performa Sales", "Tren Penjualan", "Distribusi Status Order"]
                selected_visual = st.selectbox("Pilih tampilan visualisasi:", visual_options)
                
                if selected_visual == "Data Sales":
                    st.dataframe(df_sales, use_container_width=True)
                elif selected_visual == "Performa Sales":
                    sales_by_customer = df_sales.groupby("Customer")["Amount"].sum()
                    fig1, ax1 = plt.subplots()
                    sales_by_customer.plot(kind="bar", ax=ax1)
                    ax1.set_ylabel("Total Amount")
                    ax1.set_xlabel("Customer")
                    ax1.set_title("Performa Sales")
                    st.pyplot(fig1)
                elif selected_visual == "Tren Penjualan":
                    df_sales["Date"] = pd.to_datetime(df_sales["Date"], errors="coerce")
                    sales_by_date = df_sales.groupby("Date")["Amount"].sum()
                    fig2, ax2 = plt.subplots()
                    sales_by_date.plot(kind="line", marker="o", ax=ax2)
                    ax2.set_ylabel("Total Amount")
                    ax2.set_xlabel("Date")
                    ax2.set_title("Tren Penjualan")
                    st.pyplot(fig2)
                elif selected_visual == "Distribusi Status Order":
                    status_count = df_sales["Status"].value_counts()
                    fig3, ax3 = plt.subplots()
                    ax3.pie(status_count, labels=status_count.index, autopct="%1.1f%%", startangle=90)
                    ax3.set_title("Distribusi Status Order")
                    st.pyplot(fig3)
            except Exception as e:
                st.error(f"⚠️ Gagal load data Sales: {e}")
        else:
            st.error(f"❌ File {file_path} tidak ditemukan")
        with col2:
            st.subheader("AI Suggestion")
            if file_path.exists():
                if st.button("🚀 Run AI", use_container_width=True, key="tombol_b"):
                    with st.spinner("🤖 AI is analyzing the sales data..."):
                        ai_response = call_ai_agent(
                            prompt="Analyze the sales data and provide insights and recommendations.",
                            dataframe=df_sales
                        )
                        if ai_response:
                            st.success("✅ AI analysis complete!")
                            st.json(ai_response)
                        else:
                            st.error("❌ AI analysis failed. Please try again.")
            else:
                st.info("Upload sales data to enable AI analysis.")
    
    # CRM
    elif st.session_state.selected_module == "CRM":
        crm_path = seia_dir / "CRM.json"
        st.subheader("This is the CRM visualization")
        if crm_path.exists():
            with open(crm_path, "r", encoding="utf-8") as f:
                crm_data = json.load(f)
                df_crm = pd.DataFrame(crm_data)
                st.dataframe(df_crm, use_container_width=True)
        else:
            st.error(f"❌ File {crm_path} tidak ditemukan")
        with col2:
            st.subheader("AI Suggestion")
            if crm_path.exists():
                if st.button("🚀 Run AI", use_container_width=True, key="tombol_a"):
                    with st.spinner("🤖 AI is analyzing the CRM data..."):
                        ai_response = call_ai_agent(
                            prompt="Analyze the CRM data and provide insights and recommendations.",
                            dataframe=df_crm
                        )
                        if ai_response:
                            st.success("✅ AI analysis complete!")
                            st.json(ai_response)
                        else:
                            st.error("❌ AI analysis failed. Please try again.")
            else:
                st.info("Upload CRM data to enable AI analysis.")

    # INVENTORY
    elif st.session_state.selected_module == "Inventory":
        inventory_path = seia_dir / "inventory.json"
        st.subheader("This is the Inventory visualization")
        if inventory_path.exists():
            with open(inventory_path, "r", encoding="utf-8") as f:
                inventory_data = json.load(f)
                df_inventory = pd.DataFrame(inventory_data)
                st.dataframe(df_inventory, use_container_width=True)
        else:
            st.error(f"❌ File {inventory_path} tidak ditemukan")
        with col2:
            st.subheader("AI Suggestion")
            if inventory_path.exists():
                if st.button("🚀 Run AI", use_container_width=True, key="tombol_c"):
                    with st.spinner("🤖 AI is analyzing the Inventory data..."):
                        ai_response = call_ai_agent(
                            prompt="Analyze the Inventory data and provide insights and recommendations.",
                            dataframe=df_inventory
                        )
                        if ai_response:
                            st.success("✅ AI analysis complete!")
                            st.json(ai_response)
                        else:
                            st.error("❌ AI analysis failed. Please try again.")
            else:
                st.info("Upload Inventory data to enable AI analysis.")

    # PURCHASE
    elif st.session_state.selected_module == "Purchase":
        purchase_path = seia_dir / "purchase.json"
        st.subheader("This is the Purchase visualization")
        if purchase_path.exists():
            with open(purchase_path, "r", encoding="utf-8") as f:
                purchase_data = json.load(f)
                df_purchase = pd.DataFrame(purchase_data)
                st.dataframe(df_purchase, use_container_width=True)
        else:
            st.error(f"❌ File {purchase_path} tidak ditemukan")
        with col2:
            st.subheader("AI Suggestion")
            if purchase_path.exists():
                if st.button("🚀 Run AI", use_container_width=True, key="tombol_d"):
                    with st.spinner("🤖 AI is analyzing the Purchase data..."):
                        ai_response = call_ai_agent(
                            prompt="Analyze the Purchase data and provide insights and recommendations.",
                            dataframe=df_purchase
                        )
                        if ai_response:
                            st.success("✅ AI analysis complete!")
                            st.json(ai_response)
                        else:
                            st.error("❌ AI analysis failed. Please try again.")
            else:
                st.info("Upload Purchase data to enable AI analysis.")

    # FINANCE
    elif st.session_state.selected_module == "Finance":
        st.subheader("This is the Finance visualization")
        finance_path = seia_dir / "finance.json"
        if finance_path.exists():
            with open(finance_path, "r", encoding="utf-8") as f:
                finance_data = json.load(f)
                df_finance = pd.DataFrame(finance_data)
                st.dataframe(df_finance, use_container_width=True)
        else:
            st.error(f"❌ File {finance_path} tidak ditemukan")
        with col2:
            st.subheader("AI Suggestion")
            if finance_path.exists():
                if st.button("🚀 Run AI", use_container_width=True, key="tombol_e"):
                    with st.spinner("🤖 AI is analyzing the Finance data..."):
                        ai_response = call_ai_agent(
                            prompt="Analyze the Finance data and provide insights and recommendations.",
                            dataframe=df_finance
                        )
                        if ai_response:
                            st.success("✅ AI analysis complete!")
                            st.json(ai_response)
                        else:
                            st.error("❌ AI analysis failed. Please try again.")
            else:
                st.info("Upload Finance data to enable AI analysis.")

    # PAYMENT
    elif st.session_state.selected_module == "Payment":
        st.subheader("This is the Payment visualization")
        payment_path = seia_dir / "payment.json"
        if payment_path.exists():
            with open(payment_path, "r", encoding="utf-8") as f:
                payment_data = json.load(f)
                df_payment = pd.DataFrame(payment_data)
                st.dataframe(df_payment, use_container_width=True)
        else:
            st.error(f"❌ File {payment_path} tidak ditemukan")
        with col2:
            st.subheader("AI Suggestion")
            if payment_path.exists():
                if st.button("🚀 Run AI", use_container_width=True, key="tombol_f"):
                    with st.spinner("🤖 AI is analyzing the Payment data..."):
                        ai_response = call_ai_agent(
                            prompt="Analyze the Payment data and provide insights and recommendations.",
                            dataframe=df_payment
                        )
                        if ai_response:
                            st.success("✅ AI analysis complete!")
                            st.json(ai_response)
                        else:
                            st.error("❌ AI analysis failed. Please try again.")
            else:
                st.info("Upload Payment data to enable AI analysis.")

    # CREDIT
    elif st.session_state.selected_module == "Credit":
        st.subheader("This is the Credit visualization")
        credit_path = seia_dir / "credit.json"
        if credit_path.exists():
            with open(credit_path, "r", encoding="utf-8") as f:
                credit_data = json.load(f)
                df_credit = pd.DataFrame(credit_data)
                st.dataframe(df_credit, use_container_width=True)
        else:
            st.error(f"❌ File {credit_path} tidak ditemukan")
        with col2:
            st.subheader("AI Suggestion")
            if credit_path.exists():
                if st.button("🚀 Run AI", use_container_width=True, key="tombol_g"):
                    with st.spinner("🤖 AI is analyzing the Credit data..."):
                        ai_response = call_ai_agent(
                            prompt="Analyze the Credit data and provide insights and recommendations.",
                            dataframe=df_credit
                        )
                        if ai_response:
                            st.success("✅ AI analysis complete!")
                            st.json(ai_response)
                        else:
                            st.error("❌ AI analysis failed. Please try again.")
            else:
                st.info("Upload Credit data to enable AI analysis.")

    # HR
    elif st.session_state.selected_module == "HR":
        st.subheader("This is the HR visualization")
        hr_path = seia_dir / "hr.json"
        if hr_path.exists():
            with open(hr_path, "r", encoding="utf-8") as f:
                hr_data = json.load(f)
                df_hr = pd.DataFrame(hr_data)
                st.dataframe(df_hr, use_container_width=True)
        else:
            st.error(f"❌ File {hr_path} tidak ditemukan")
        with col2:
            st.subheader("AI Suggestion")
            if hr_path.exists():
                if st.button("🚀 Run AI", use_container_width=True, key="tombol_h"):
                    with st.spinner("🤖 AI is analyzing the HR data..."):
                        ai_response = call_ai_agent(
                            prompt="Analyze the HR data and provide insights and recommendations.",
                            dataframe=df_hr
                        )
                        if ai_response:
                            st.success("✅ AI analysis complete!")
                            st.json(ai_response)
                        else:
                            st.error("❌ AI analysis failed. Please try again.")
            else:
                st.info("Upload HR data to enable AI analysis.")

    # GA
    elif st.session_state.selected_module == "GA":
        st.subheader("This is the GA visualization")
        ga_path = seia_dir / "ga.json"
        if ga_path.exists():
            with open(ga_path, "r", encoding="utf-8") as f:
                ga_data = json.load(f)
                df_ga = pd.DataFrame(ga_data)
                st.dataframe(df_ga, use_container_width=True)
        else:
            st.error(f"❌ File {ga_path} tidak ditemukan")
        with col2:
            st.subheader("AI Suggestion")
            if ga_path.exists():
                if st.button("🚀 Run AI", use_container_width=True, key="tombol_i"):
                    with st.spinner("🤖 AI is analyzing the GA data..."):
                        ai_response = call_ai_agent(
                            prompt="Analyze the GA data and provide insights and recommendations.",
                            dataframe=df_ga
                        )
                        if ai_response:
                            st.success("✅ AI analysis complete!")
                            st.json(ai_response)
                        else:
                            st.error("❌ AI analysis failed. Please try again.")
            else:
                st.info("Upload GA data to enable AI analysis.")

    else:
        for content in module_contents.get(
            st.session_state.selected_module,
            [f"📄 Content for {st.session_state.selected_module} is not available yet"]
        ):
            st.info(content)

    # st.write("")
    # if st.button("🚀 Run AI", use_container_width=True):
    #     st.success(f"AI running for module {st.session_state.selected_module}...")

# with col2:
#     st.subheader("AI Suggestion")
#     st.markdown(f"""
#     <div style="background:#222;padding:15px;border-radius:10px;
#                 box-shadow:0px 3px 8px rgba(0,0,0,0.5);margin-top:10px">
#         <b>🤖 AI Suggestion:</b><br>
#         Placeholder untuk modul <b>{st.session_state.selected_module}</b>
#     </div>
#     """, unsafe_allow_html=True)
    
