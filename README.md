📘 BANBEIS EIIN Data Scraper

A Selenium-based automation tool that extracts institutional and student data from the BANBEIS portal using EIIN numbers.

This project scrapes:

✅ Institute basic information

✅ Academic levels

✅ Secondary & Higher Secondary groups

✅ Management & Nationalization data

✅ Student class-wise enrollment data (Section 2.2)

🚀 Features
1️⃣ Master Institute Data Extraction

For each EIIN, the scraper collects:

Institute Name (BN & EN)

Institute Type

Division

District

Thana

Mobile

City Corporation

Institution Level (১.২.২)

Secondary Group (১.২.৩)

Higher Secondary Group (১.২.৩.১)

Establish Date

Primary Level Attached (১.২.৭)

Management Type (১.৩.১)

Nationalization Date (১.৩.২)

Saved into:

banbeis_data.xlsx

2️⃣ Student Data Extraction (Section 2.2)

After collecting basic data, the scraper automatically:

Clicks শিক্ষার্থী-১

Extracts table data from section ২.২ শ্রেণি ও বিভাগভিত্তিক শিক্ষার্থীর সংখ্যা

Collects:

EIIN

Class

Group

Total Students

Female Students

Saved into:

student_2_2_all.xlsx


This structure allows easy data analysis and filtering.

🧠 Project Structure
project-folder/
│
├── banbeis_scraper.py
├── eiin_list_full.txt
├── banbeis_data.xlsx
├── student_2_2_all.xlsx
└── README.md

⚙️ Requirements

Python 3.9+

Google Chrome

ChromeDriver (handled automatically via webdriver-manager)

Install dependencies:

pip install selenium pandas webdriver-manager openpyxl

▶️ How To Run

Add EIIN numbers into:

eiin_list_full.txt


Example:

107865
107861
134716


Run:

python banbeis_scraper.py

🔁 Smart Features

Skips already scraped EIIN

Auto-waits for page loading

Handles toast notifications

Prevents missing table data

Shows processing counter:

Example output:

[3/150] Processing EIIN: 107865
Master data saved.
Student data saved.

📊 Output Format
📌 Master File

banbeis_data.xlsx

EIIN	Institute Name BN	Division	Management	...
📌 Student File

student_2_2_all.xlsx

EIIN	Class	Group	Total	Female

This normalized format makes it ideal for:

Power BI

Excel Pivot Tables

Pandas analysis

Database import

🛡 Error Handling

The script safely handles:

Missing elements

No search results

Page load delays

Unexpected layout changes

Failed EIINs are skipped automatically.

⚠️ Important Notes

This scraper is intended for educational and analytical purposes.

Use responsibly and avoid excessive request load.

Do not run massive scraping without delay configuration.

💡 Future Improvements

Possible upgrades:

Retry failed EIIN automatically

Multi-threaded scraping

Logging system

Export to CSV

Database storage (PostgreSQL / MySQL)

Headless deployment server version

👨‍💻 Author

Developed as a BANBEIS automation and analytics project using Selenium + Python.
banbeis_env\Scripts\activate
pip install -r requirements.txt
python banbeis_scraper.py
