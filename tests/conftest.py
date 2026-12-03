import pytest
from selenium import webdriver
from pathlib import Path


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)

    yield driver

    driver.quit()


@pytest.fixture
def page_url():
    html_file = Path(__file__).resolve().parents[1] / "index.html"
    return html_file.as_uri()