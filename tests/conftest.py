import pytest
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
import os


@pytest.fixture
def driver():
    edge_options = Options()
    edge_options.add_argument("--start-maximized")
    
    driver_path = os.path.join(os.getcwd(), "msedgedriver.exe")
    service = Service(driver_path)

    driver = webdriver.Edge(service=service, options=edge_options)

    yield driver

    driver.quit()