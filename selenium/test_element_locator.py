import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

def setup_driver():
    driver = webdriver.Chrome()
    driver.get("https://www.selenium.dev/selenium/web/locators_tests/locators.html")
    return driver

def test_class_name_locator():
    driver = setup_driver()
    element = driver.find_element(By.CLASS_NAME, "information")
    assert element is not None
    assert element.tag_name == "input"
    driver.quit()

def test_css_selector_Locator():
    driver = setup_driver()
    element =  driver.find_element(By.CSS_SELECTOR, "#fname")
    assert element is not None
    assert element.get_attribute("value") == "Jane"
    driver.quit()

def test_id_locator():
    driver =setup_driver()
    element = driver.find_element(By.ID, "lname")
    assert element is not None
    assert element.get_attribute("value") == "Doe"
    driver.quit()

def test_name_locator():
    driver = setup_driver()
    element = driver.find_element(By.NAME, "newsletter")
    assert element is not None
    assert element.tag_name == "input"
    assert element.get_attribute("value") == "1"
    assert element.is_selected() == False
    driver.quit()

def test_link_text_locator():
    driver = setup_driver()
    element = driver.find_element(By.LINK_TEXT, "Selenium Official Page")
    assert element is not None
    assert element.get_attribute("href") == "https://www.selenium.dev/"
    driver.quit()

def test_partial_link_text_locator():
    driver = setup_driver()
    element = driver.find_element(By.PARTIAL_LINK_TEXT, "Official Page")
    assert element is not None
    assert element.get_attribute("href") == "https://www.selenium.dev/"
    driver.quit()

def test_tag_name_locator():
    driver = setup_driver()
    element = driver.find_element(By.TAG_NAME, "a")
    assert element is not None
    assert element.get_attribute("href") == "https://www.selenium.dev/"
    driver.quit()

def test_xpath_locator():
    driver = setup_driver()
    element = driver.find_element(By.XPATH, "//input[@value='f']")
    assert element is not None
    assert element.get_attribute("type") == "radio"
    driver.quit()
