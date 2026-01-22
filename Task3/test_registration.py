import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


URL = "https://chulo-solutions.github.io/qa-internship/"


# ------------------ DRIVER SETUP ------------------
def setup_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    return driver


# ------------------ COMMON UTILITIES ------------------
def fill_form(driver, username, password, card, phone):
    wait = WebDriverWait(driver, 10)

    wait.until(EC.presence_of_element_located((By.ID, "username"))).clear()
    driver.find_element(By.ID, "username").send_keys(username)

    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys(password)

    driver.find_element(By.ID, "creditCard").clear()
    driver.find_element(By.ID, "creditCard").send_keys(card)

    phone_input = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//input[@placeholder='(XXX) XXX-XXXX']")
        )
    )
    phone_input.clear()
    phone_input.send_keys(phone)

    driver.find_element(By.TAG_NAME, "button").click()


def get_alert_text(driver):
    alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
    text = alert.text
    alert.accept()
    return text


# ------------------ TEST CASES ------------------

def test_valid_registration():
    driver = setup_driver()
    driver.get(URL)

    fill_form(
        driver,
        username="TestUser123",
        password="Test@1234",
        card="4111111111111111",
        phone="(123) 456-7890"
    )

    alert_text = get_alert_text(driver)
    assert alert_text == "Form submitted successfully!"

    driver.quit()


def test_invalid_username():
    driver = setup_driver()
    driver.get(URL)

    fill_form(
        driver,
        username="abc",
        password="Test@1234",
        card="4111111111111111",
        phone="(123) 456-7890"
    )

    alert_text = get_alert_text(driver)
    assert "Username must be alphanumeric" in alert_text

    driver.quit()


def test_invalid_password():
    driver = setup_driver()
    driver.get(URL)

    fill_form(
        driver,
        username="ValidUser",
        password="test123",
        card="4111111111111111",
        phone="(123) 456-7890"
    )

    alert_text = get_alert_text(driver)
    assert "Password must be" in alert_text

    driver.quit()


def test_invalid_credit_card():
    driver = setup_driver()
    driver.get(URL)

    fill_form(
        driver,
        username="ValidUser",
        password="Test@1234",
        card="123456789012",
        phone="(123) 456-7890"
    )

    alert_text = get_alert_text(driver)
    assert "Invalid credit card" in alert_text

    driver.quit()


def test_invalid_phone_number():
    driver = setup_driver()
    driver.get(URL)

    fill_form(
        driver,
        username="ValidUser",
        password="Test@1234",
        card="4111111111111111",
        phone="1234567890"
    )

    alert_text = get_alert_text(driver)
    assert "phone number" in alert_text.lower()

    driver.quit()
