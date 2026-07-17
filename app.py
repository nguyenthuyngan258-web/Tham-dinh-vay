Python
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Thẩm định Vay", layout="wide")
st.title("🏦 Ứng dụng Thẩm định Tín dụng")

with st.sidebar:
    st.header("Thông tin khách hàng")
    amount = st.slider("Số tiền vay (triệu)", 10, 2000, 500)
    income = st.number_input("Thu nhập/tháng (triệu)", 10.0)
    debt = st.number_input("Dư nợ cũ (triệu)", 0.0)
    term = st.selectbox("Thời hạn (tháng)", [12, 24, 36, 60])

# Tính toán
dti = ((amount/term + debt) / income) * 100 if income > 0 else 0

col1, col2 = st.columns(2)
with col1:
    st.metric("Tỷ lệ DTI", f"{dti:.1f}%")
    if dti < 40: st.success("Hồ sơ ĐẠT")
    else: st.error("Hồ sơ CẦN XEM XÉT")

with col2:
    df = pd.DataFrame({'Loại': ['Vay', 'Dư nợ'], 'Giá trị': [amount/term, debt]})
    fig = px.pie(df, values='Giá trị', names='Loại')
    st.plotly_chart(fig)