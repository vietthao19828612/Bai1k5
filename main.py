import streamlit as st
import pandas as pd
data = {'Thành phố': ['HN', 'HCM', 'HP'],
        'Tình hình thời tiết':['Quang mây', 'Quang mây', 'ít mây'],
       'Nhiệt độ':[21, 28, 21],
       'Tốc độ gió':[14, 16, 18],
       'Hướng gió':['ĐN', 'Đ', 'ĐN'],
       'Chất lượng không khí':['Xấu','Vừa phải','Tuyệt']}
df = pd.DataFrame(data)
df.to_csv('DA_bai1.csv', index=False, encoding='utf-8')
df = pd.read_csv('DA_bai1.csv', encoding='utf-8')
st.write('Thông tin thời tiết 1 số tỉnh')
st.dataframe(df)
