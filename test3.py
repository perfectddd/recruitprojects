import streamlit as st
import pandas as pd

st.set_page_config(page_title="ระบบสรุปผลตามตำบล", layout="wide")

st.title("📊 ระบบสรุปผลตรวจเลือกทหาร แยกตามตำบล")

uploaded_file = st.file_uploader("อัปโหลดไฟล์ Excel", type=["xlsx"])

if uploaded_file:

    # อ่านทุก Sheet
    sheets = pd.read_excel(uploaded_file, sheet_name=None)

    data_all = []

    for name, df in sheets.items():
        df["sheet"] = name
        data_all.append(df)

    df = pd.concat(data_all, ignore_index=True)

    st.success("โหลดไฟล์สำเร็จ")

    st.subheader("ข้อมูลทั้งหมด")
    st.dataframe(df, use_container_width=True)

    # ตรวจว่ามี column ตำบลไหม
    tambon_col = None

    for col in df.columns:
        if "ตำบล" in str(col):
            tambon_col = col
            break

    if tambon_col:

        st.subheader("เลือกตำบล")

        tambon_list = df[tambon_col].dropna().unique()

        tambon_select = st.selectbox(
            "ตำบล",
            sorted(tambon_list)
        )

        df_tambon = df[df[tambon_col] == tambon_select]

        st.subheader(f"ข้อมูลตำบล {tambon_select}")

        st.dataframe(df_tambon, use_container_width=True)

        st.subheader("สรุปจำนวน")

        summary = df.groupby(tambon_col).size().reset_index(name="จำนวน")

        st.dataframe(summary)

        # Download
        st.subheader("Export Excel")

        excel_file = "report_tambon.xlsx"

        summary.to_excel(excel_file, index=False)

        with open(excel_file, "rb") as file:
            st.download_button(
                label="ดาวน์โหลดรายงาน",
                data=file,
                file_name="report_tambon.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

    else:
        st.error("ไม่พบคอลัมน์ 'ตำบล' ในไฟล์")