import pytest
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from selenium import webdriver
from config import ENVIRONMENTS
import openpyxl
from datetime import datetime
import os

# --- ENVIRONMENT FIXTURES ---
def pytest_addoption(parser):
    parser.addoption("--env", action="store", default="dev", help="Environment to run tests against")

@pytest.fixture
def base_url(request):
    env = request.config.getoption("--env")
    return ENVIRONMENTS[env]

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

# --- EXCEL REPORTING ---
def pytest_runtest_makereport(item, call):
    """Hook to capture test results & screenshots"""
    if call.when == "call":
        outcome = "PASSED" if call.excinfo is None else "FAILED"
        test_name = item.name

        # Make reports folder
        os.makedirs("reports", exist_ok=True)

        # Screenshot if failed
        screenshot_path = ""
        if outcome == "FAILED" and "driver" in item.funcargs:
            driver = item.funcargs["driver"]
            screenshot_path = f"reports/{test_name}_{datetime.now().strftime('%Y%m%d%H%M%S')}.png"
            driver.save_screenshot(screenshot_path)

        # Excel file
        file_path = "reports/test_results.xlsx"

        # Load/create workbook
        if os.path.exists(file_path):
            wb = openpyxl.load_workbook(file_path)
        else:
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "Results"
            ws.append(["Test Name", "Status", "Timestamp", "Screenshot"])

        ws = wb["Results"]
        ws.append([test_name, outcome, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), screenshot_path])
        wb.save(file_path)
