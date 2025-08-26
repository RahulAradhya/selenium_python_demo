from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Test Case: Login and Search Employee in OrangeHRM

# Step 1: Open Browser and Navigate
driver = webdriver.Chrome()   # You can also use Firefox(), Edge(), etc.
driver.maximize_window()
driver.get("https://opensource-demo.orangehrmlive.com/")

