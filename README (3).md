
# 🧾 Indian Court Case Metadata Fetcher

This is a Streamlit-based web application that allows users to enter court case details (Case Type, Number, Year) and fetch metadata such as:

- Parties involved
- Filing date
- Next hearing date
- Downloadable judgment PDF (if available)

---

## 🏛 Court Targeted

- **Faridabad District Court**, via **eCourts India Portal**
- Case data fetched via valid **CNR number** constructed using inputs

---

## 🛡 CAPTCHA Strategy

- This app bypasses the need for CAPTCHA by directly querying using the CNR number.
- No CAPTCHA solver was required or used.

---

## 🧰 Tech Stack

- Python
- Streamlit
- BeautifulSoup
- Requests
- CSV for query logging

---

## 🚀 Setup Instructions

1. Clone this repo:
```bash
git clone https://github.com/your-username/court-case-fetcher.git
cd court-case-fetcher

