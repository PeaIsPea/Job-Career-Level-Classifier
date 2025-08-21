import streamlit as st
import joblib
import pandas as pd

# Load the trained model
# The model file is assumed to be in the same directory as this app.py file
try:
    model = joblib.load('best_model.pkl')
    st.success("Mô hình đã được tải thành công!")
except FileNotFoundError:
    st.error(
        "Lỗi: Không tìm thấy tệp 'random_forest_model.joblib'. Vui lòng đảm bảo tệp mô hình nằm cùng thư mục với file app.py.")
    st.stop()

# --- Streamlit App UI ---
st.set_page_config(page_title="Dự đoán Cấp độ Nghề nghiệp", layout="centered")

st.markdown("""
    <style>
        .main-header {
            font-size: 36px;
            font-weight: bold;
            color: #1a73e8;
            text-align: center;
        }
        .subheader {
            font-size: 24px;
            font-weight: 500;
            color: #333;
            text-align: center;
        }
        .stButton>button {
            background-color: #4285F4;
            color: white;
            font-weight: bold;
            border-radius: 8px;
            border: 2px solid #4285F4;
        }
        .stButton>button:hover {
            background-color: #357ae8;
            border: 2px solid #357ae8;
        }
        .stTextInput, .stTextArea {
            border-radius: 8px;
        }
    </style>
""", unsafe_allow_html=True)

st.title("Ứng dụng Dự đoán Cấp độ Nghề nghiệp")
st.markdown("<p class='subheader'>Nhập thông tin công việc để nhận dự đoán về cấp độ nghề nghiệp.</p>",
            unsafe_allow_html=True)

# Input fields for user
st.header("Thông tin vị trí công việc")
title = st.text_input("Tiêu đề công việc", "Technical Professional Lead - Process")
location = st.text_input("Vị trí", "Houston, TX")
industry = st.text_input("Ngành nghề", "Machinery and Industrial Facilities Eng")
function = st.text_input("Chức năng công việc", "production_manufacturing")
description = st.text_area("Mô tả công việc", """
    Responsible for the study, design, and implementation of new or existing production processes, ensuring efficiency, quality, and cost-effectiveness. Collaborates with cross-functional teams to troubleshoot issues and optimize workflow. Requires a strong background in engineering and project management.
""")

# Prediction button
if st.button("Dự đoán"):
    if not title or not location or not industry or not function or not description:
        st.warning("Vui lòng điền đầy đủ tất cả các trường thông tin.")
    else:
        # Create a DataFrame from the input data to match the model's input format
        input_data = pd.DataFrame([{
            'title': title,
            'location': location,
            'description': description,
            'function': function,
            'industry': industry
        }])

        # Make prediction
        try:
            prediction = model.predict(input_data)
            predicted_career_level = prediction[0]

            # Display the prediction result
            st.markdown("---")
            st.markdown(
                f"### Cấp độ nghề nghiệp được dự đoán là: **<span style='color:green;'>{predicted_career_level}</span>**",
                unsafe_allow_html=True)
            st.markdown("---")

        except Exception as e:
            st.error(f"Đã xảy ra lỗi trong quá trình dự đoán: {e}")