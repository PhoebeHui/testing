import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

def setup_driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://www.selenium.dev/selenium/web/inputs.html")
    return driver

def test_is_displayed():
    driver = setup_driver()
    is_email_visiable = driver.find_element(By.NAME, "email_input").is_displayed()
    assert is_email_visiable == True
    driver.quit()

def test_is_enabled():
    driver = setup_driver()
    is_enabled_button = driver.find_element(By.NAME, "button_input").is_enabled()
    assert is_enabled_button == True
    driver.quit()

def test_is_selected():
    driver = setup_driver()
    is_selected_checkbox = driver.find_element(By.NAME, "checkbox_input").is_selected()
    assert is_selected_checkbox == True
    driver.quit()

def test_get_tag_name():
    driver = setup_driver()
    email_tag_name = driver.find_element(By.NAME, "email_input").tag_name
    assert email_tag_name == "input"
    driver.quit()

def test_size_pistion():
    driver = setup_driver()
    rect =driver.find_element(By.NAME, "range_input").rect
    assert rect["x"] == 10
    assert rect["y"] == 136.2375030517578
    assert rect["height"] == 16
    assert rect["width"] == 129
    driver.quit()

def test_get_css_value():
    driver = setup_driver()
    css_value = driver.find_element(By.NAME, "color_input").value_of_css_property("font-size")
    assert css_value == "13.3333px"
    driver.quit()

def test_text_content():
    driver =setup_driver()
    text_content = driver.find_element(By.TAG_NAME, "h1").text
    assert text_content == "Testing Inputs"
    driver.quit()

def test_fetch_attribute():
    driver = setup_driver()
    attribute_value = driver.find_element(By.NAME, "email_input").get_attribute("value")
    assert attribute_value == "admin@localhost"
    driver.quit()