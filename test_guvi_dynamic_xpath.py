# file name: test_guvi_dynamic_xpath.py

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


BASE_URL = "https://www.guvi.in/"


@pytest.fixture
def driver():
    """
    Launch Chrome browser and open the GUVI website.
    Close the browser after test execution.
    """
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    driver.get(BASE_URL)
    yield driver
    driver.quit()


def test_find_parent_element(driver):
    """
    Find the parent element of the 'Courses' menu item.
    """
    parent_element = driver.find_element(
        By.XPATH,
        "//a[normalize-space()='Courses']/parent::*"
    )
    assert parent_element is not None


def test_find_first_child_element(driver):
    """
    Find the first child element of the parent of 'Courses'.
    """
    first_child = driver.find_element(
        By.XPATH,
        "//a[normalize-space()='Courses']/parent::*/*[1]"
    )
    assert first_child is not None


def test_find_second_sibling(driver):
    """
    Find the second following sibling of the parent element of 'Courses'.
    """
    second_sibling = driver.find_element(
        By.XPATH,
        "//a[normalize-space()='Courses']/parent::*/following-sibling::*[2]"
    )
    assert second_sibling is not None


def test_find_parent_of_href_element(driver):
    """
    Find the parent element of the first element that contains 'href' attribute.
    """
    parent_of_href = driver.find_element(
        By.XPATH,
        "(//*[@href])[1]/parent::*"
    )
    assert parent_of_href is not None


def test_find_all_ancestors(driver):
    """
    Find all ancestor elements of the 'Courses' menu item.
    """
    ancestors = driver.find_elements(
        By.XPATH,
        "//a[normalize-space()='Courses']/ancestor::*"
    )
    assert len(ancestors) > 0


def test_find_all_following_siblings(driver):
    """
    Find all following siblings of the parent element of 'Courses'.
    """
    following_siblings = driver.find_elements(
        By.XPATH,
        "//a[normalize-space()='Courses']/parent::*/following-sibling::*"
    )
    assert len(following_siblings) > 0


def test_find_all_preceding_elements(driver):
    """
    Find all preceding elements of the 'Courses' menu item.
    """
    preceding_elements = driver.find_elements(
        By.XPATH,
        "//a[normalize-space()='Courses']/preceding::*"
    )
    assert len(preceding_elements) > 0