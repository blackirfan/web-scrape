# import os
# import time
# import pandas as pd
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from webdriver_manager.chrome import ChromeDriverManager

# URL = "http://202.72.235.217:3082/"
# OUTPUT_FILE = "banbeis_data.xlsx"
# STUDENT_FILE = "student_2_2_all.xlsx"

# # ------------------------------
# # LOAD EIIN LIST
# # ------------------------------
# with open("eiin_list_full.txt", "r") as file:
#     eiin_list = [line.strip() for line in file if line.strip()]

# print(f"Total EIIN Loaded: {len(eiin_list)}")

# # ------------------------------
# # SETUP BROWSER
# # ------------------------------
# options = webdriver.ChromeOptions()
# options.add_argument("--start-maximized")
# # options.add_argument("--headless=new")

# driver = webdriver.Chrome(
#     service=Service(ChromeDriverManager().install()),
#     options=options
# )

# wait = WebDriverWait(driver, 25)

# # ------------------------------
# # SAFE FUNCTIONS
# # ------------------------------

# def safe_label_text(label_for):
#     try:
#         return driver.find_element(
#             By.XPATH,
#             f"//label[@for='{label_for}']/following-sibling::p"
#         ).text.strip()
#     except:
#         return "N/A"

# def wait_for_table_rows():
#     wait.until(lambda d: len(
#         d.find_elements(By.XPATH, "//table//tbody/tr")
#     ) > 0)

# def wait_toast_disappear():
#     try:
#         wait.until(EC.invisibility_of_element_located(
#             (By.CLASS_NAME, "Toastify__toast")
#         ))
#     except:
#         pass

# # ------------------------------
# # SECTION EXTRACTION FUNCTIONS
# # ------------------------------

# def get_active_levels():
#     try:
#         container = driver.find_element(
#             By.XPATH,
#             "//label[normalize-space()='১.২.২ প্রতিষ্ঠানের স্তর']/following-sibling::div[1]"
#         )
#         checked = container.find_elements(By.XPATH, ".//input[@checked]/parent::span")
#         return ", ".join([c.text.strip() for c in checked]) if checked else "N/A"
#     except:
#         return "N/A"

# def get_secondary_group():
#     try:
#         container = driver.find_element(
#             By.XPATH,
#             "//label[normalize-space()='১.২.৩ গ্রুপ মাধ্যমিক/দাখিল শাখা']/following-sibling::div[1]"
#         )
#         checked = container.find_elements(By.XPATH, ".//input[@checked]/parent::span")
#         return ", ".join([c.text.strip() for c in checked]) if checked else "N/A"
#     except:
#         return "N/A"

# def get_higher_secondary_group():
#     try:
#         container = driver.find_element(
#             By.XPATH,
#             "//label[normalize-space()='১.২.৩.১ গ্রুপ উচ্চ মাধ্যমিক/আলিম শাখা']/following-sibling::*[1]"
#         )

#         checked = container.find_elements(By.XPATH, ".//input[@checked]/parent::span")

#         if checked:
#             return ", ".join([c.text.strip() for c in checked])

#         return container.text.strip() if container.text.strip() else "N/A"

#     except:
#         return "N/A"

# def get_primary_level_attached():
#     try:
#         return driver.find_element(
#             By.XPATH,
#             "//label[normalize-space()='১.২.৭ সংযুক্ত প্রাথমিক স্তর আছে কি?']/following-sibling::p"
#         ).text.strip()
#     except:
#         return "N/A"

# def get_management_type():
#     try:
#         return driver.find_element(
#             By.XPATH,
#             "//label[normalize-space()='১.৩.১ ব্যবস্থাপনা']/following-sibling::p"
#         ).text.strip()
#     except:
#         return "N/A"

# def get_nationalization_date():
#     try:
#         return driver.find_element(
#             By.XPATH,
#             "//label[normalize-space()='১.৩.২ সরকারি হলে জাতীয়করণের তারিখ']/following::input[1]"
#         ).get_attribute("value").strip()
#     except:
#         return "N/A"

# # ------------------------------
# # CREATE MASTER FILE
# # ------------------------------

# master_columns = [
#     "EIIN",
#     "Institute Name BN",
#     "Institute Name EN",
#     "Institute Type",
#     "Division",
#     "District",
#     "Thana",
#     "Mobile",
#     "City Corporation",
#     "Institution Level (1.2.2)",
#     "Secondary Group (1.2.3)",
#     "Higher Secondary Group (1.2.3.1)",
#     "Establish Date",
#     "Primary Level Attached (1.2.7)",
#     "Management (1.3.1)",
#     "Nationalization Date (1.3.2)"
# ]

# if not os.path.exists(OUTPUT_FILE):
#     pd.DataFrame(columns=master_columns).to_excel(OUTPUT_FILE, index=False)

# if not os.path.exists(STUDENT_FILE):
#     pd.DataFrame(columns=["EIIN","Class","Group","Total","Female"])\
#         .to_excel(STUDENT_FILE, index=False)

# existing_df = pd.read_excel(OUTPUT_FILE)
# scraped_eiins = existing_df["EIIN"].astype(str).tolist()

# # ------------------------------
# # START SCRAPING
# # ------------------------------

# for eiin in eiin_list:

#     if eiin in scraped_eiins:
#         print(f"Skipping {eiin}")
#         continue

#     try:
#         print(f"\nProcessing EIIN: {eiin}")
#         driver.get(URL)

#         wait.until(EC.presence_of_element_located(
#             (By.XPATH, "//input[@placeholder='EIIN number']")
#         ))

#         driver.find_element(
#             By.XPATH, "//input[@placeholder='EIIN number']"
#         ).send_keys(eiin)

#         driver.find_element(
#             By.XPATH, "//button[contains(text(),'Find Institute')]"
#         ).click()

#         wait_for_table_rows()
#         wait_toast_disappear()

#         rows = driver.find_elements(By.XPATH, "//table//tbody/tr")
#         if not rows:
#             continue

#         view_button = rows[0].find_element(By.XPATH, ".//button[contains(.,'View')]")
#         driver.execute_script("arguments[0].click();", view_button)

#         wait.until(EC.presence_of_element_located((By.ID, "instituteHeaderAnim")))
#         wait.until(lambda d: "(" in d.find_element(By.ID, "instituteHeaderAnim").text)

#         header_text = driver.find_element(By.ID, "instituteHeaderAnim").text.strip()

#         institute_name_bn = header_text.split("(")[0].strip()
#         eiin_number = header_text.split("(")[-1].replace(")", "").strip()

#         institute_type = driver.find_element(
#             By.XPATH,"(//div[contains(@class,'text-type')]//strong)[2]"
#         ).text.strip()

#         institute_name_en = safe_label_text("instituteName")
#         division = safe_label_text("division")
#         district = safe_label_text("district")
#         thana = safe_label_text("upazila")
#         mobile = safe_label_text("mobile")
#         city_corporation = safe_label_text("cityCorporationNameBn")

#         institute_level = get_active_levels()
#         secondary_group = get_secondary_group()
#         higher_secondary_group = get_higher_secondary_group()
#         establish_date = safe_label_text("establish_date")
#         primary_attached = get_primary_level_attached()
#         management = get_management_type()
#         nationalization_date = get_nationalization_date()

#         # SAVE MASTER DATA
#         new_row = pd.DataFrame([{
#             "EIIN": eiin_number,
#             "Institute Name BN": institute_name_bn,
#             "Institute Name EN": institute_name_en,
#             "Institute Type": institute_type,
#             "Division": division,
#             "District": district,
#             "Thana": thana,
#             "Mobile": mobile,
#             "City Corporation": city_corporation,
#             "Institution Level (1.2.2)": institute_level,
#             "Secondary Group (1.2.3)": secondary_group,
#             "Higher Secondary Group (1.2.3.1)": higher_secondary_group,
#             "Establish Date": establish_date,
#             "Primary Level Attached (1.2.7)": primary_attached,
#             "Management (1.3.1)": management,
#             "Nationalization Date (1.3.2)": nationalization_date
#         }])

#         master_df = pd.read_excel(OUTPUT_FILE)
#         master_df = pd.concat([master_df, new_row], ignore_index=True)
#         master_df.to_excel(OUTPUT_FILE, index=False)

#         print(f"Saved Master Data {eiin_number}")

#         # =====================================
#         # STUDENT-১ → SECTION 2.2 EXTRACTION
#         # =====================================

#         student_tab = wait.until(EC.element_to_be_clickable(
#             (By.XPATH, "//a[contains(text(),'শিক্ষার্থী-১')]")
#         ))
#         driver.execute_script("arguments[0].click();", student_tab)

#         wait.until(EC.presence_of_element_located(
#             (By.XPATH, "//h5[contains(text(),'২.২')]")
#         ))

#         table_rows = driver.find_elements(By.XPATH, "//table/tbody/tr")
#         student_data = []

#         for row in table_rows:
#             cols = row.find_elements(By.TAG_NAME, "td")

#             if len(cols) < 4:
#                 continue

#             class_name = cols[0].text.strip()
#             group_name = cols[1].text.strip()

#             try:
#                 total = cols[2].find_element(By.TAG_NAME,"input").get_attribute("value")
#                 female = cols[3].find_element(By.TAG_NAME,"input").get_attribute("value")
#             except:
#                 continue

#             if class_name and total.isdigit():
#                 student_data.append({
#                     "EIIN": eiin_number,
#                     "Class": class_name,
#                     "Group": group_name if group_name else "--",
#                     "Total": total,
#                     "Female": female
#                 })

#         if student_data:
#             student_df = pd.read_excel(STUDENT_FILE)
#             student_df = pd.concat(
#                 [student_df, pd.DataFrame(student_data)],
#                 ignore_index=True
#             )
#             student_df.to_excel(STUDENT_FILE, index=False)

#             print(f"Saved Student Data {eiin_number}")

#     except Exception as e:
#         print(f"FAILED {eiin} -> {e}")
#         continue

# driver.quit()
# print("\nAll Done ✅")
import os
import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

URL = "http://202.72.235.217:3082/"
OUTPUT_FILE = "banbeis_data.xlsx"
STUDENT_FILE = "student_2_2_all.xlsx"

# ------------------------------
# LOAD EIIN LIST
# ------------------------------
with open("eiin_list_full.txt", "r") as file:
    eiin_list = [line.strip() for line in file if line.strip()]

total_eiin = len(eiin_list)
print(f"\nTotal EIIN Loaded: {total_eiin}")

# ------------------------------
# SETUP BROWSER
# ------------------------------
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
# options.add_argument("--headless=new")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

wait = WebDriverWait(driver, 30)

# ------------------------------
# SAFE FUNCTIONS
# ------------------------------

def safe_label_text(label_for):
    try:
        return driver.find_element(
            By.XPATH,
            f"//label[@for='{label_for}']/following-sibling::p"
        ).text.strip()
    except:
        return "N/A"

def wait_for_table_rows():
    wait.until(lambda d: len(
        d.find_elements(By.XPATH, "//table//tbody/tr")
    ) > 0)

def wait_toast_disappear():
    try:
        wait.until(EC.invisibility_of_element_located(
            (By.CLASS_NAME, "Toastify__toast")
        ))
    except:
        pass

# ------------------------------
# SECTION EXTRACTION FUNCTIONS
# ------------------------------

def get_active_levels():
    try:
        container = driver.find_element(
            By.XPATH,
            "//label[normalize-space()='১.২.২ প্রতিষ্ঠানের স্তর']/following-sibling::div[1]"
        )
        checked = container.find_elements(By.XPATH, ".//input[@checked]/parent::span")
        return ", ".join([c.text.strip() for c in checked]) if checked else "N/A"
    except:
        return "N/A"

def get_secondary_group():
    try:
        container = driver.find_element(
            By.XPATH,
            "//label[normalize-space()='১.২.৩ গ্রুপ মাধ্যমিক/দাখিল শাখা']/following-sibling::div[1]"
        )
        checked = container.find_elements(By.XPATH, ".//input[@checked]/parent::span")
        return ", ".join([c.text.strip() for c in checked]) if checked else "N/A"
    except:
        return "N/A"

def get_higher_secondary_group():
    try:
        container = driver.find_element(
            By.XPATH,
            "//label[normalize-space()='১.২.৩.১ গ্রুপ উচ্চ মাধ্যমিক/আলিম শাখা']/following-sibling::*[1]"
        )
        checked = container.find_elements(By.XPATH, ".//input[@checked]/parent::span")

        if checked:
            return ", ".join([c.text.strip() for c in checked])

        return container.text.strip() if container.text.strip() else "N/A"
    except:
        return "N/A"

def get_primary_level_attached():
    try:
        return driver.find_element(
            By.XPATH,
            "//label[normalize-space()='১.২.৭ সংযুক্ত প্রাথমিক স্তর আছে কি?']/following-sibling::p"
        ).text.strip()
    except:
        return "N/A"

def get_management_type():
    try:
        return driver.find_element(
            By.XPATH,
            "//label[normalize-space()='১.৩.১ ব্যবস্থাপনা']/following-sibling::p"
        ).text.strip()
    except:
        return "N/A"

def get_nationalization_date():
    try:
        return driver.find_element(
            By.XPATH,
            "//label[normalize-space()='১.৩.২ সরকারি হলে জাতীয়করণের তারিখ']/following::input[1]"
        ).get_attribute("value").strip()
    except:
        return "N/A"

# ------------------------------
# CREATE MASTER FILE
# ------------------------------

master_columns = [
    "EIIN",
    "Institute Name BN",
    "Institute Name EN",
    "Institute Type",
    "Division",
    "District",
    "Thana",
    "Mobile",
    "City Corporation",
    "Institution Level (1.2.2)",
    "Secondary Group (1.2.3)",
    "Higher Secondary Group (1.2.3.1)",
    "Establish Date",
    "Primary Level Attached (1.2.7)",
    "Management (1.3.1)",
    "Nationalization Date (1.3.2)"
]

if not os.path.exists(OUTPUT_FILE):
    pd.DataFrame(columns=master_columns).to_excel(OUTPUT_FILE, index=False)

if not os.path.exists(STUDENT_FILE):
    pd.DataFrame(columns=["EIIN","Class","Group","Total","Female"])\
        .to_excel(STUDENT_FILE, index=False)

existing_df = pd.read_excel(OUTPUT_FILE)
scraped_eiins = existing_df["EIIN"].astype(str).tolist()

# ------------------------------
# START SCRAPING
# ------------------------------

processed_count = 0

for index, eiin in enumerate(eiin_list, start=1):

    print(f"\n[{index}/{total_eiin}] Processing EIIN: {eiin}")

    if eiin in scraped_eiins:
        print("Already scraped → Skipping")
        continue

    try:
        driver.get(URL)

        wait.until(EC.presence_of_element_located(
            (By.XPATH, "//input[@placeholder='EIIN number']")
        ))

        search_box = driver.find_element(
            By.XPATH, "//input[@placeholder='EIIN number']"
        )
        search_box.clear()
        search_box.send_keys(eiin)

        driver.find_element(
            By.XPATH, "//button[contains(text(),'Find Institute')]"
        ).click()

        wait_for_table_rows()
        wait_toast_disappear()

        rows = driver.find_elements(By.XPATH, "//table//tbody/tr")
        if not rows:
            print("No result found.")
            continue

        view_button = rows[0].find_element(By.XPATH, ".//button[contains(.,'View')]")
        driver.execute_script("arguments[0].click();", view_button)

        wait.until(EC.presence_of_element_located((By.ID, "instituteHeaderAnim")))
        wait.until(lambda d: "(" in d.find_element(By.ID, "instituteHeaderAnim").text)

        header_text = driver.find_element(By.ID, "instituteHeaderAnim").text.strip()

        institute_name_bn = header_text.split("(")[0].strip()
        eiin_number = header_text.split("(")[-1].replace(")", "").strip()

        institute_type = driver.find_element(
            By.XPATH,"(//div[contains(@class,'text-type')]//strong)[2]"
        ).text.strip()

        # --- Extract Fields ---
        institute_name_en = safe_label_text("instituteName")
        division = safe_label_text("division")
        district = safe_label_text("district")
        thana = safe_label_text("upazila")
        mobile = safe_label_text("mobile")
        city_corporation = safe_label_text("cityCorporationNameBn")

        institute_level = get_active_levels()
        secondary_group = get_secondary_group()
        higher_secondary_group = get_higher_secondary_group()
        establish_date = safe_label_text("establish_date")
        primary_attached = get_primary_level_attached()
        management = get_management_type()
        nationalization_date = get_nationalization_date()

        # --- Save Master ---
        new_row = pd.DataFrame([{
            "EIIN": eiin_number,
            "Institute Name BN": institute_name_bn,
            "Institute Name EN": institute_name_en,
            "Institute Type": institute_type,
            "Division": division,
            "District": district,
            "Thana": thana,
            "Mobile": mobile,
            "City Corporation": city_corporation,
            "Institution Level (1.2.2)": institute_level,
            "Secondary Group (1.2.3)": secondary_group,
            "Higher Secondary Group (1.2.3.1)": higher_secondary_group,
            "Establish Date": establish_date,
            "Primary Level Attached (1.2.7)": primary_attached,
            "Management (1.3.1)": management,
            "Nationalization Date (1.3.2)": nationalization_date
        }])

        master_df = pd.read_excel(OUTPUT_FILE)
        master_df = pd.concat([master_df, new_row], ignore_index=True)
        master_df.to_excel(OUTPUT_FILE, index=False)

        print("Master data saved.")

        # =====================================
        # STUDENT-১ → SECTION 2.2
        # =====================================

        student_tab = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//a[contains(text(),'শিক্ষার্থী-১')]")
        ))
        driver.execute_script("arguments[0].click();", student_tab)

        wait.until(EC.presence_of_element_located(
            (By.XPATH, "//h5[contains(text(),'২.২')]")
        ))

        time.sleep(2)  # ensure full render

        table_rows = driver.find_elements(By.XPATH, "//table/tbody/tr")

        student_data = []

        for row in table_rows:
            cols = row.find_elements(By.TAG_NAME, "td")

            if len(cols) < 4:
                continue

            class_name = cols[0].text.strip()
            group_name = cols[1].text.strip()

            try:
                total = cols[2].find_element(By.TAG_NAME,"input").get_attribute("value")
                female = cols[3].find_element(By.TAG_NAME,"input").get_attribute("value")
            except:
                continue

            if class_name and total.isdigit():
                student_data.append({
                    "EIIN": eiin_number,
                    "Class": class_name,
                    "Group": group_name if group_name else "--",
                    "Total": total,
                    "Female": female
                })

        if student_data:
            student_df = pd.read_excel(STUDENT_FILE)
            student_df = pd.concat(
                [student_df, pd.DataFrame(student_data)],
                ignore_index=True
            )
            student_df.to_excel(STUDENT_FILE, index=False)
            print("Student data saved.")

        processed_count += 1

    except Exception as e:
        print(f"FAILED {eiin} -> {e}")
        continue

driver.quit()

print(f"\nCompleted Successfully.")
print(f"Total Successfully Processed EIIN: {processed_count}")


