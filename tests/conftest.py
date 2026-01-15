import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time


@pytest.fixture(scope="function")
def setup():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")

    wait = WebDriverWait(driver, 30)

    # -----------------------------
    # 1️⃣ Wait for full page load
    # -----------------------------
    wait.until(lambda d: d.execute_script("return document.readyState") == "complete")

    # -----------------------------
    # 2️⃣ Remove ads & footer (DemoQA fix)
    # -----------------------------
    try:
        driver.execute_script("""
            let ads = document.getElementsByTagName('iframe');
            for(let i=0; i<ads.length; i++){
                ads[i].remove();
            }
            let footer = document.querySelector('footer');
            if(footer){ footer.remove(); }
        """)
    except:
        pass

    # -----------------------------
    # 3️⃣ Retry logic for element load
    # -----------------------------
    retries = 3
    for attempt in range(retries):
        try:
            wait.until(EC.presence_of_element_located((By.ID, "firstName")))
            break
        except:
            if attempt == retries - 1:
                raise
            time.sleep(2)
            driver.refresh()
            wait.until(lambda d: d.execute_script("return document.readyState") == "complete")

    yield driver

    driver.quit()
