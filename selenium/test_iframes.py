from selenium import webdriver
from selenium.webdriver.common.by import By

def setup_driver():
    driver = webdriver.Chrome()
    driver.get("https://www.selenium.dev/selenium/web/iframes.html")
    return driver

def test_webelement():  # Switch to iframe using WebElement
    driver = setup_driver()

    # locate to iframe
    iframe = driver.find_element(By.ID, "iframe1")
    driver.switch_to.frame(iframe)
    assert "We Leave From Here" in driver.page_source

    element = driver.find_element(By.ID, "email")
    element.send_keys("admin@selenium.dev")
    element.clear()
    driver.switch_to.default_content()

    driver.quit()

def test_name_id():
    driver = setup_driver()

    iframe = driver.find_element(By.NAME, "iframe1-name")
    driver.switch_to.frame(iframe)
    assert "We Leave From Here"  in driver.page_source
    
    element = driver.find_element(By.ID, "email")
    element.send_keys("admin@selenium.dev")
    element.clear()
    driver.switch_to.default_content()
    driver.quit()

def test_index():
    driver = setup_driver()
    driver.switch_to.frame(0)
    assert "We Leave From Here"  in driver.page_source
    driver.switch_to.default_content()
    driver.quit()

