# 2_exchange_rate.py
import streamlit as st
import requests

def get_exchange_rates(api_key, base_currency="USD"):
    """ดึงข้อมูลอัตราแลกเปลี่ยนล่าสุดจาก ExchangeRate-API"""
    api_url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/{base_currency}"
    try:
        response = requests.get(api_url)
        data = response.json()
        if data.get("result") == "success":
            return data.get("conversion_rates")
        else:
            st.error(f"API Error: {data.get('error-type', 'ไม่สามารถดึงข้อมูลได้')}")
            return None
    except requests.exceptions.RequestException as e:
        st.error(f"ไม่สามารถเชื่อมต่อกับ API ได้: {e}")
        return None

# --- ส่วนแสดงผลของเว็บแอปพลิเคชัน ---
st.title("อัตราแลกเปลี่ยนจาก USD")

# !!! สำคัญ: กรุณานำ API Key ของคุณมาใส่ตรงนี้ !!!
API_KEY = "0c0b69a0aa4a7a3a91b5d33c" 

if API_KEY == "YOUR_API_KEY":
    st.warning("กรุณาใส่ API Key ของคุณในโค้ดก่อนรันแอปพลิเคชัน")
else:
    rates = get_exchange_rates(API_KEY)

    if rates:
        currency_options = ["THB", "JPY", "EUR", "GBP", "AED", "CNY", "KRW", "SGD"]
        
        st.subheader(f"1 USD = {rates.get('THB', 'N/A'):.2f} THB")

        selected_currency = st.selectbox("เลือกสกุลเงิน", currency_options)
        selected_rate = rates.get(selected_currency)

        if selected_rate:
            # แก้ไขจาก delta_text เป็น delta
            st.metric(
                label=f"อัตราแลกเปลี่ยนสำหรับ {selected_currency}",
                value=f"{selected_rate:.4f}",
                delta=f"1 USD = {selected_rate:.4f} {selected_currency}"
            )
        else:
            st.error(f"ไม่พบข้อมูลสำหรับสกุลเงิน {selected_currency}")