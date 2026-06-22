from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

URL = "https://www.saucedemo.com/"
VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"


def start_browser():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    driver.get(URL)
    return driver


# Positive Test
def test_valid_login():
    driver = start_browser()

    driver.find_element(By.ID, "user-name").send_keys(VALID_USERNAME)
    driver.find_element(By.ID, "password").send_keys(VALID_PASSWORD)
    driver.find_element(By.ID, "login-button").click()

    assert "inventory" in driver.current_url
    print("✅ Valid Login Passed")

    time.sleep(2)
    driver.quit()


# Invalid Username
def test_invalid_username():
    driver = start_browser()

    driver.find_element(By.ID, "user-name").send_keys("wrong_user")
    driver.find_element(By.ID, "password").send_keys(VALID_PASSWORD)
    driver.find_element(By.ID, "login-button").click()

    error = driver.find_element(By.TAG_NAME, "h3").text
    assert "Username and password do not match" in error
    print("✅ Invalid Username Passed")

    time.sleep(2)
    driver.quit()


# Invalid Password
def test_invalid_password():
    driver = start_browser()

    driver.find_element(By.ID, "user-name").send_keys(VALID_USERNAME)
    driver.find_element(By.ID, "password").send_keys("wrong_password")
    driver.find_element(By.ID, "login-button").click()

    error = driver.find_element(By.TAG_NAME, "h3").text
    assert "Username and password do not match" in error
    print("✅ Invalid Password Passed")

    time.sleep(2)
    driver.quit()


# Empty Username
def test_empty_username():
    driver = start_browser()

    driver.find_element(By.ID, "password").send_keys(VALID_PASSWORD)
    driver.find_element(By.ID, "login-button").click()

    error = driver.find_element(By.TAG_NAME, "h3").text
    assert "Username is required" in error
    print("✅ Empty Username Passed")

    time.sleep(2)
    driver.quit()


# Empty Password
def test_empty_password():
    driver = start_browser()

    driver.find_element(By.ID, "user-name").send_keys(VALID_USERNAME)
    driver.find_element(By.ID, "login-button").click()

    error = driver.find_element(By.TAG_NAME, "h3").text
    assert "Password is required" in error
    print("✅ Empty Password Passed")

    time.sleep(2)
    driver.quit()


# Empty Username and Password
def test_empty_fields():
    driver = start_browser()

    driver.find_element(By.ID, "login-button").click()

    error = driver.find_element(By.TAG_NAME, "h3").text
    assert "Username is required" in error
    print("✅ Empty Fields Passed")

    time.sleep(2)
    driver.quit()