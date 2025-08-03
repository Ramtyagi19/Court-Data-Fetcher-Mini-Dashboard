import streamlit as st
import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime

# ------------------------
# Utility Functions
# ------------------------

def fetch_case_data(cnr_number):
    url = "https://services.ecourts.gov.in/ecourtindia_v6/?p=casestatus/view&cnrno=" + cnr_number

    headers = {'User-Agent': 'Mozilla/5.0'}

    response = requests.get(url, headers=headers)

    if "Case Status not found" in response.text or response.status_code != 200:
        return None

    soup = BeautifulSoup(response.text, 'html.parser')

    case_data = {}

    try:
        tables = soup.find_all("table", class_="table table-bordered")
        if len(tables) < 3:
            return None

        # Table 1: Parties and case details
        rows1 = tables[0].find_all("tr")
        for row in rows1:
            cols = row.find_all("td")
            if len(cols) == 2:
                key = cols[0].text.strip().replace(":", "")
                val = cols[1].text.strip()
                case_data[key] = val

        # Table 2: Hearing Dates (Last one)
        rows2 = tables[2].find_all("tr")
        if len(rows2) > 1:
            last_row = rows2[-1].find_all("td")
            if len(last_row) >= 3:
                case_data["Next Hearing Date"] = last_row[2].text.strip()

        # PDF Link
        pdf_tag = soup.find("a", href=True, string="Click here for Judgment")
        if pdf_tag:
            case_data["Judgment PDF Link"] = "https://services.ecourts.gov.in" + pdf_tag['href']

        return case_data

    except Exception as e:
        st.error("Parsing error: " + str(e))
        return None


def log_query(cnr_number, status):
    with open("query_log.csv", mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now(), cnr_number, status])

# ------------------------
# Streamlit App UI
# ------------------------

st.set_page_config(page_title="Court Case Metadata Fetcher", layout="centered")

st.title("📄 Indian Court Case Metadata Fetcher")

st.markdown("""
Enter your case details below to retrieve the latest case status, hearing dates, and judgment PDF.

This app uses the [eCourts India](https://services.ecourts.gov.in) public portal.
""")

with st.form("case_form"):
    case_type = st.text_input("Case Type (e.g., CWP, CRM, CS)")
    case_number = st.text_input("Case Number (e.g., 1234)")
    case_year = st.text_input("Filing Year (e.g., 2023)")

    submitted = st.form_submit_button("🔍 Search")

if submitted:
    if not (case_type and case_number and case_year):
        st.warning("Please fill all fields.")
    else:
        # Construct fake CNR (Faridabad court example)
        cnr_prefix = "HRFB01"
        case_num_padded = str(case_number).zfill(6)
        cnr_number = cnr_prefix + case_num_padded + case_year

        st.info(f"Searching for CNR: `{cnr_number}`...")

        data = fetch_case_data(cnr_number)

        if data:
            log_query(cnr_number, "Success ✅")
            st.success("✅ Case Found")

            st.subheader("🧾 Case Details")
            st.write(f"**CNR Number**: {cnr_number}")
            st.write(f"**Case Title**: {data.get('Petitioner and Advocate', 'N/A')} vs {data.get('Respondent and Advocate', 'N/A')}")
            st.write(f"**Filing Date**: {data.get('Filing Number', 'N/A')}")
            st.write(f"**Next Hearing Date**: {data.get('Next Hearing Date', 'N/A')}")
            st.write(f"**Status**: {data.get('Stage of Case', 'N/A')}")

            if "Judgment PDF Link" in data:
                st.markdown(f"[📥 Download Judgment PDF]({data['Judgment PDF Link']})", unsafe_allow_html=True)
            else:
                st.info("No judgment PDF available yet.")

        else:
            log_query(cnr_number, "Not Found ❌")
            st.error("❌ Case not found. Please verify your details or try another case.")

# ------------------------
# Footer
# ------------------------
st.markdown("---")
st.markdown("Built with ❤️ for Internship Task 1. | [GitHub Repo](#) | [Demo Video](#)")
