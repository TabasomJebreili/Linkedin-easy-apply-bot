from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
import time
import os
from dotenv import load_dotenv


load_dotenv()

EMAIL = os.getenv('EMAIL')
PASSWORD = os.getenv('PASSWORD')

option = webdriver.ChromeOptions()
option.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=option)
driver.get("https://www.linkedin.com/jobs/search/?currentJobId=4208737201&f_AL=true&f_E=1&f_WT=2&geoId=101165590&ke"
           "ywords=python%20intern&origin=JOB_SEARCH_PAGE_JOB_FILTER&refresh=true&spellCorrectionEnabled=true")


def close_application():
    close = driver.find_element(By.CSS_SELECTOR, value='button[aria-label="Dismiss"][class*="artdeco-modal__dismiss"]')
    close.click()
    discard_application = driver.find_element(By.CSS_SELECTOR, value='button[data-control-name*="discard"]')
    discard_application.click()


time.sleep(2)
sign_in_button = driver.find_element(By.XPATH, value='//*[@id="base-contextual-sign-in-modal"]'
                                                     '/div/section/div/div/div/div[2]/button')
sign_in_button.click()

time.sleep(2)
email_input = driver.find_element(By.ID, value="base-sign-in-modal_session_key")
email_input.send_keys(EMAIL)
password_input = driver.find_element(By.ID, value="base-sign-in-modal_session_password")
password_input.send_keys(PASSWORD, Keys.ENTER)

time.sleep(3)
job_list_container = driver.find_element(By.CSS_SELECTOR, "[class*='job-card-container--clickable']")
for _ in range(15):
    driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", job_list_container)
    time.sleep(1)

list_of_jobs = driver.find_elements(By.CLASS_NAME, value="job-card-container__link")

for each_job in list_of_jobs:
    each_job.click()
    time.sleep(1)
    try:
        easy_apply_button = driver.find_element(By.XPATH, value='//*[@id="jobs-apply-button-id"]/span')
    except NoSuchElementException:
        continue
    else:
        easy_apply_button.click()
    try:
        phone_number_input = driver.find_element(By.CSS_SELECTOR, value="input.artdeco-text-input--input")
    except NoSuchElementException:
        print("changed phone number input html code")
        try:
            close_application()
        except NoSuchElementException:
            print("close button or discard button has changed")
    else:
        phone_number_input.send_keys("9332638266")
    try:
        submit_button = driver.find_element(By.CSS_SELECTOR, value="button.artdeco-button__text")
    except NoSuchElementException:
        print("submit button html code has changed")
        try:
            close_application()
        except NoSuchElementException:
            print("close button or discard button has changed")
    else:
        submit_button.click()
        try:
            close_success_submit_window = driver.find_element(By.XPATH, value='//*[@id="ember1032"]/svg/use')
            close_success_submit_window.click()
        except NoSuchElementException:
            print("close submit button has changed")


driver.quit()
