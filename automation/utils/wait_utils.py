"""Selenium explicit wait utilities."""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException


def wait_for_element(driver, by, value, timeout=20):
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located((by, value)))

def wait_for_clickable(driver, by, value, timeout=20):
    return WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable((by, value)))

def wait_for_visible(driver, by, value, timeout=20):
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located((by, value)))

def wait_for_text(driver, by, value, text, timeout=20):
    return WebDriverWait(driver, timeout).until(
        EC.text_to_be_present_in_element((by, value), text))

def wait_for_url_contains(driver, text, timeout=20):
    return WebDriverWait(driver, timeout).until(
        EC.url_contains(text))

def wait_for_page_load(driver, timeout=30):
    WebDriverWait(driver, timeout).until(
        lambda d: d.execute_script("return document.readyState") == "complete")

def element_exists(driver, by, value, timeout=5):
    try:
        wait_for_element(driver, by, value, timeout)
        return True
    except TimeoutException:
        return False
