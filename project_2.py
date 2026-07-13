from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import logging
import time

# -------------------- CONFIG --------------------

URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"

logging.basicConfig(
    filename="test_results.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Selenium Manager automatically manages ChromeDriver
driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 10)


# -------------------- COMMON FUNCTIONS --------------------

def open_site():
    driver.get(URL)


def login(username, password):
    open_site()

    wait.until(
        EC.visibility_of_element_located((By.NAME, "username"))
    ).send_keys(username)

    driver.find_element(By.NAME, "password").send_keys(password)

    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    time.sleep(3)


def logout():
    try:
        wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, ".oxd-userdropdown-tab"))
        ).click()

        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//a[text()='Logout']"))
        ).click()

        print("Logout Successful")
        logging.info("Logout Successful")

    except Exception:
        pass


# -------------------- TEST CASE 1 --------------------

def tc1_login_excel():
    print("\nTC1 - Login using Excel")

    data = pd.read_excel("TestData.xlsx")

    for index, row in data.iterrows():

        username = row["Username"]
        password = row["Password"]

        print(f"\nTesting : {username}")

        login(username, password)

        if "dashboard" in driver.current_url.lower():
            print("PASS")
            logging.info(f"{username} Login Success")
            logout()

        else:
            try:
                error = driver.find_element(
                    By.CLASS_NAME,
                    "oxd-alert-content-text"
                ).text

                print("FAIL :", error)

            except Exception:
                print("FAIL")


# -------------------- TEST CASE 2 --------------------

def tc2_homepage():
    print("\nTC2 - Homepage")

    open_site()

    print("Title :", driver.title)

    assert "OrangeHRM" in driver.title

    print("PASS")


# -------------------- TEST CASE 3 --------------------

def tc3_login_fields():
    print("\nTC3 - Login Fields")

    open_site()

    username = wait.until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )

    password = driver.find_element(By.NAME, "password")

    print("Username :", username.is_displayed())
    print("Password :", password.is_displayed())


# -------------------- TEST CASE 4 --------------------

def tc4_menu():

    print("\nTC4 - Dashboard Menu")

    login("Admin", "admin123")

    menus = [
        "Admin",
        "PIM",
        "Leave",
        "Time",
        "Recruitment",
        "My Info",
        "Performance",
        "Dashboard"
    ]

    for menu in menus:

        try:

            wait.until(
                EC.visibility_of_element_located(
                    (By.XPATH, f"//span[text()='{menu}']")
                )
            )

            print(menu, "FOUND")

        except:
            print(menu, "NOT FOUND")

    logout()


# -------------------- TEST CASE 5 --------------------

def tc5_create_user():

    print("\nTC5 - Create User")

    login("Admin", "admin123")

    print("Create User logic goes here")

    logout()


# -------------------- TEST CASE 6 --------------------

def tc6_search_user():

    print("\nTC6 - Search User")

    login("Admin", "admin123")

    print("Search User logic goes here")

    logout()


# -------------------- TEST CASE 7 --------------------

def tc7_forgot_password():

    print("\nTC7 - Forgot Password")

    open_site()

    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//p[contains(text(),'Forgot')]"))
    ).click()

    wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "username"))
    ).send_keys("Admin")

    driver.find_element(
        By.XPATH,
        "//button[@type='submit']"
    ).click()

    print("Password Reset Submitted")


# -------------------- TEST CASE 8 --------------------

def tc8_myinfo():

    print("\nTC8 - My Info")

    login("Admin", "admin123")

    driver.find_element(
        By.XPATH,
        "//span[text()='My Info']"
    ).click()

    print("My Info Opened")

    logout()


# -------------------- TEST CASE 9 --------------------

def tc9_leave():

    print("\nTC9 - Leave")

    login("Admin", "admin123")

    driver.find_element(
        By.XPATH,
        "//span[text()='Leave']"
    ).click()

    print("Leave Page Opened")

    logout()


# -------------------- TEST CASE 10 --------------------

def tc10_claim():

    print("\nTC10 - Claim")

    login("Admin", "admin123")

    try:
        driver.find_element(
            By.XPATH,
            "//span[text()='Claim']"
        ).click()

        print("Claim Module Opened")

    except:
        print("Claim Module Not Available")

    logout()


# -------------------- MAIN --------------------

try:

    tc1_login_excel()
    tc2_homepage()
    tc3_login_fields()
    tc4_menu()
    tc5_create_user()
    tc6_search_user()
    tc7_forgot_password()
    tc8_myinfo()
    tc9_leave()
    tc10_claim()

finally:

    driver.quit()

    print("\nAll Test Cases Completed")
