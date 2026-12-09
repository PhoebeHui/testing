from selenium import webdriver

def test_cookies():
    driver = webdriver.Chrome()
    try:
        driver.get("http://www.example.com")
        driver.delete_all_cookies()

        driver.add_cookie({"name": "foo", "value": "bar"})
        cookie = driver.get_cookie("foo")
        assert cookie is not None
        assert cookie["value"] == "bar"

        driver.add_cookie({"name": "test1", "value": "cookie1"})
        driver.add_cookie({"name": "test2", "value": "cookie2"})
        cookies = {cookie["name"]: cookie for cookie in driver.get_cookies()}
        assert cookies["test1"]["value"] == "cookie1"
        assert cookies["test2"]["value"] == "cookie2"

        driver.delete_cookie("test1")
        assert driver.get_cookie("test1") is None
        assert driver.get_cookie("test2") is not None

        driver.delete_all_cookies()
        assert driver.get_cookies() == []
    finally:
        driver.quit()

def test_same_side_cookie_attr():
    driver = webdriver.Chrome()
    try:
        driver.get("http://www.example.com")

        driver.add_cookie({"name": "foo", "value": "value", "sameSite": "Strict"})
        driver.add_cookie({"name": "foo1", "value": "value", "sameSite": "Lax"})

        cookie1 = driver.get_cookie("foo")
        cookie2 = driver.get_cookie("foo1")

        assert cookie1 is not None
        assert cookie1["sameSite"] == "Strict"
        assert cookie2 is not None
        assert cookie2["sameSite"] == "Lax"
    finally:
        driver.quit()
