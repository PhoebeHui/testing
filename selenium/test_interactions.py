import pytest
from selenium import webdriver


def test_browers_interaction():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://www.selenium.dev")
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")

    url = driver.current_url
    assert url == "https://www.selenium.dev/selenium/web/web-form.html"

    title = driver.title
    assert title == "Web form"

    driver.back()
    title = driver.title
    assert title == "Selenium"

    driver.forward()
    title = driver.title
    assert title == "Web form"

    driver.refresh()
    title = driver.title
    assert title == "Web form"

    driver.quit()

