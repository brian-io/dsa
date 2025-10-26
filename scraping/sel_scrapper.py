from selenium import webdriver

website = "https://www.adamchoi.co.uk/overs/detailed"
path = '/home/brian/Documents/chromedriver-linux64/chromedriver'

driver = webdriver.Chrome(path)
# driver = webdriver.Chrome(service=cService)
driver.get(website)

driver.find_element_by_class_name()




driver.quit()