import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By

class TestWebApp(unittest.TestCase):

    def setUp(self):
        # Launch Chrome browser
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_open_google(self):
        driver = self.driver
        driver.get("https://www.google.com")
        self.assertIn("Google", driver.title)

    def test_search_google(self):
        driver = self.driver
        driver.get("https://www.google.com")
        search_box = driver.find_element(By.NAME, "q")
        search_box.send_keys("Katalon Studio")
        search_box.submit()
        self.assertIn("Katalon Studio", driver.page_source)

    def tearDown(self):
        # Close browser after each test
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
