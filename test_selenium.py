from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

options = Options()
options.add_argument("--headless=new")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")

service = Service("chromedriver.exe")

driver = webdriver.Chrome(service=service, options=options)

driver.get("https://example.com")
print("Title:", driver.title)

driver.quit()
