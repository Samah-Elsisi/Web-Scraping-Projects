from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import requests
import time

link = 'https://www.amazon.eg/-/en/'

service = Service(ChromeDriverManager().install())
browser = webdriver.Chrome(service=service)
page = browser.get(link)

time.sleep(5)
search_bar = browser.find_element('id','twotabsearchtextbox')
search_bar.send_keys('Smart Watch')
time.sleep(5)
search_button = browser.find_element('id','nav-search-submit-button')
search_button.click()
time.sleep(5)
