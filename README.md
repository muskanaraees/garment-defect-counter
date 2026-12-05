# Garment Defect Counter & Chart

A Streamlit application for recording four common sewing defects and displaying their counts in a bar chart.

## Features
- Enter counts for broken stitch, skip stitch, puckering, and stain
- View total defects
- Identify the most common defect
- Display a bar chart and defect table
- Download the entered results as a CSV report

## Run locally
1. Install the required packages: `pip install -r requirements.txt`
2. Run: `streamlit run app.py`

## Sample data
`sample_defects.csv` contains illustrative example counts only. Replace them with actual inspection data.

## Limitation and responsible use
The app uses manually entered counts. It does not use computer vision or a trained machine-learning model, and it does not automatically detect garment defects. Results depend on accurate inspection and data entry.
