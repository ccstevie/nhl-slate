import chromedriver_autoinstaller
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import requests
import pandas as pd
from datetime import date, timedelta
from functools import reduce
import os
from shutil import which
from bs4 import BeautifulSoup
from io import StringIO
import json

chromedriver_autoinstaller.install()

def _setup_chrome_options():
    """Set up standardized Chrome options for all Selenium operations."""
    options = ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--start-maximized")
    
    # Ensure Chrome binary is found to prevent hangs
    chrome_path = which("google-chrome") or which("google-chrome-stable")
    if chrome_path:
        options.binary_location = chrome_path
    
    return options


def get_games():
    url = "https://www.rotowire.com/hockey/nhl-lineups.php"

    options = _setup_chrome_options()
    driver = webdriver.Chrome(options=options)

    # Prevent infinite hangs
    driver.set_page_load_timeout(20)
    driver.set_script_timeout(20)

    try:
        driver.get(url)
