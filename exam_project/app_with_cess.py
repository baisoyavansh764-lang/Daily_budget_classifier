# File: app_with_cess.py
import streamlit as st

st.title('Tiered Income Tax & Utility Fee Calculator')
income = st.number_input('Annual Income (Rs. in Lakhs):', min_value=0.0, value=7.5)

if st.button('Compute Tax Liability'):
    if income <= 3.0:
        tax = 0.0
    elif income <= 7.0:
        tax = (income - 3.0) * 0.05 * 100000
    elif income <= 10.0:
        tax = (4.0 * 0.05 * 100000) + ((income - 7.0) * 0.10 * 100000)
    else:
        tax = (4.0 * 0.05 * 100000) + (3.0 * 0.10 * 100000) + ((income - 10.0) * 0.20 * 100000)
    cess = tax * 0.04
    total_tax = tax + cess
    st.success(f'Gross Income: Rs. {income:.2f} Lakhs | Tax: Rs. {tax:,.2f} | Cess (4%): Rs. {cess:,.2f} | Total: Rs. {total_tax:,.2f}')
