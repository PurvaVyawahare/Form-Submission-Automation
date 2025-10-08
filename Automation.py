from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time

# Setup Chrome driver
service = Service("C:\\chromedriver.exe")
driver = webdriver.Chrome(service=service)

# Open web form page
driver.get("https://www.selenium.dev/selenium/web/web-form.html")
driver.maximize_window()
time.sleep(2)

# Function to clear all fields before each test
def clear_fields():
    driver.find_element(By.NAME, "my-text").clear()
    driver.find_element(By.NAME, "my-password").clear()
    driver.find_element(By.NAME, "my-textarea").clear()


#  Test Case 1: Valid form submission

clear_fields()
driver.find_element(By.NAME, "my-text").send_keys("Purva Test")
driver.find_element(By.NAME, "my-password").send_keys("test123")
driver.find_element(By.NAME, "my-textarea").send_keys("This is a valid test submission.")
driver.find_element(By.CSS_SELECTOR, "button").click()
time.sleep(2)

if "Form submitted" in driver.page_source:
    print("Test Case 1 Passed  : Valid form submitted successfully!")
else:
    print("Test Case 1 Failed  : Valid form submission unsuccessful.")

driver.back()
time.sleep(2)


#  Test Case 2: Empty fields submission

clear_fields()
driver.find_element(By.CSS_SELECTOR, "button").click()
time.sleep(2)

if "Form submitted" not in driver.page_source:
    print("Test Case 2 Passed  : Properly handled empty field submission.")
else:
    print("Test Case 2 Failed  : Form accepted empty input.")

driver.back()
time.sleep(2)

#  Test Case 3: Input with special characters

clear_fields()
driver.find_element(By.NAME, "my-text").send_keys("@@@###$$$")
driver.find_element(By.NAME, "my-password").send_keys("&&&^^^***")
driver.find_element(By.NAME, "my-textarea").send_keys("Testing special chars !@#$%^&*()")
driver.find_element(By.CSS_SELECTOR, "button").click()
time.sleep(2)

if "Form submitted" in driver.page_source:
    print("Test Case 3 Passed  : Special characters accepted without crash.")
else:
    print("Test Case 3 Failed  : Page did not handle special characters well.")

driver.back()
time.sleep(2)


#  Test Case 4: Very long text input

clear_fields()
long_text = "Purva" * 200  # 1000+ characters
driver.find_element(By.NAME, "my-text").send_keys(long_text)
driver.find_element(By.NAME, "my-password").send_keys("Password123")
driver.find_element(By.NAME, "my-textarea").send_keys("This is a long text test." * 50)
driver.find_element(By.CSS_SELECTOR, "button").click()
time.sleep(2)

if "Form submitted" in driver.page_source:
    print("Test Case 4 Passed  : Form handled long input gracefully.")
else:
    print("Test Case 4 Failed  : Long input caused submission failure.")

driver.back()
time.sleep(2)


#  Test Case 5: Slow typing simulation

clear_fields()
for char in "PurvaSlow":
    driver.find_element(By.NAME, "my-text").send_keys(char)
    time.sleep(0.3)  # simulate slow typing

driver.find_element(By.NAME, "my-password").send_keys("slowpass")
driver.find_element(By.NAME, "my-textarea").send_keys("Testing slow typing speed.")
driver.find_element(By.CSS_SELECTOR, "button").click()
time.sleep(2)

if "Form submitted" in driver.page_source:
    print("Test Case 5 Passed  : Form works fine even with slow typing.")
else:
    print("Test Case 5 Failed  : Form unstable with slow typing.")

# Close browser
time.sleep(2)
driver.quit()
