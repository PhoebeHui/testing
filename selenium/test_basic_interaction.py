import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

def setup_driver():
    driver =webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://www.selenium.dev/selenium/web/inputs.html")
    return driver

def test_click():
    driver = setup_driver()
    check_input = driver.find_element(By.NAME, "checkbox_input")
    check_input.click()
    assert check_input.is_selected() == False
    driver.quit()

def test_send_keys():
    driver = setup_driver()
    email_input = driver.find_element(By.NAME, "email_input")
    
    email_input.clear()
    assert email_input.get_attribute("value") == ""

    email = "admin@localhost.dev"
    email_input.send_keys(email)
    assert email_input.get_attribute("value") == email

    driver.quit()
 