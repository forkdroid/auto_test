def test_login_success(driver, base_url):
    driver.get(base_url)

    # Enter username
    driver.find_element("id", "user-name").send_keys("standard_user")

    # Enter password
    driver.find_element("id", "password").send_keys("secret_sauce")

    # Click login button
    driver.find_element("id", "login-button").click()

    # Validate login by checking page title / URL
    assert "inventory" in driver.current_url
