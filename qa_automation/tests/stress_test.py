import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

USERNAME_INPUT = (By.ID, "user-name")
PASSWORD_INPUT = (By.ID, "password")
LOGIN_BUTTON = (By.ID, "login-button")
MENU_BUTTON = (By.ID, "react-burger-menu-btn")
LOGOUT_BUTTON = (By.ID, "logout_sidebar_link")

USERNAME = "standard_user"
PASSWORD = "secret_sauce"

@pytest.mark.parametrize("attempt", range(15))
def test_login_logout_stress(driver, base_url, attempt):
    driver.get(base_url)

    wait = WebDriverWait(driver, 10)

    # --- Login ---
    wait.until(EC.presence_of_element_located(USERNAME_INPUT)).send_keys(USERNAME)
    wait.until(EC.presence_of_element_located(PASSWORD_INPUT)).send_keys(PASSWORD)
    wait.until(EC.element_to_be_clickable(LOGIN_BUTTON)).click()

    # --- Logout ---
    wait.until(EC.element_to_be_clickable(MENU_BUTTON)).click()
    wait.until(EC.element_to_be_clickable(LOGOUT_BUTTON)).click()

    print(f"✅ Completed login/logout attempt {attempt+1}")
