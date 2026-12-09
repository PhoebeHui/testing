import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def setup_driver():
    driver = webdriver.Chrome()
    driver.get("https://www.selenium.dev/documentation/webdriver/interactions/alerts/")
    return driver

def test_alerts():
    driver = setup_driver()
    element = driver.find_element(By.LINK_TEXT, "See an example alert")
    element.click()

    wait = WebDriverWait(driver, 10) # explicit wait
    alert = wait.until(EC.alert_is_present())
    text = alert.text
    assert text == "Sample alert"
    alert.accept()
    driver.quit()

def test_confirm_alert():
    driver = setup_driver()
    element = driver.find_element(By.LINK_TEXT, "See a sample confirm")
    driver.execute_script("arguments[0].click();", element)
 
    wait = WebDriverWait(driver, timeout = 2)
    alert = wait.until(EC.alert_is_present())
    text = alert.text
    assert text == "Are you sure?"
    alert.dismiss()
    driver.quit()


def test_prompt_alert():
    driver =  setup_driver()
    element = driver.find_element(By.LINK_TEXT, "See a sample prompt")
    driver.execute_script("arguments[0].click();", element)

    wait = WebDriverWait(driver, timeout = 2)
    alert = wait.until(EC.alert_is_present())
    alert.send_keys("Selenium")
    text = alert.text
    assert text == "What is your tool of choice?"
    alert.accept()
    driver.quit()