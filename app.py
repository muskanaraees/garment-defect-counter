import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Garment Defect Counter", page_icon="🧵", layout="centered")

st.title("Garment Defect Counter & Chart")
st.write("Record sewing defects and identify the most common defect.")

st.subheader("Enter Defect Counts")
broken_stitch = st.number_input("Broken stitch", min_value=0, step=1)
skip_stitch = st.number_input("Skip stitch", min_value=0, step=1)
puckering = st.number_input("Puckering", min_value=0, step=1)
stain = st.number_input("Stain", min_value=0, step=1)

defect_data = {
    "Defect": ["Broken stitch", "Skip stitch", "Puckering", "Stain"],
    "Count": [int(broken_stitch), int(skip_stitch), int(puckering), int(stain)]
}
df = pd.DataFrame(defect_data)

total = int(df["Count"].sum())
st.subheader("Results")
col1, col2 = st.columns(2)
col1.metric("Total defects", total)

if total > 0:
    top_row = df.loc[df["Count"].idxmax()]
    col2.metric("Most common defect", top_row["Defect"])
    st.bar_chart(df.set_index("Defect"))
else:
    col2.metric("Most common defect", "No defects entered")
    st.info("Enter one or more defect counts to display the chart.")

st.subheader("Defect Details")
st.dataframe(df, use_container_width=True)

csv_data = df.to_csv(index=False).encode("utf-8")
st.download_button("Download defect report (CSV)", csv_data, "garment_defect_report.csv", "text/csv")

st.caption(
    "Responsible use: This app records manually entered defect counts. "
    "Results depend on accurate inspection and data entry. It does not automatically "
    "detect defects or replace trained quality inspectors."
)
