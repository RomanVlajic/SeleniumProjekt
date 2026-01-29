from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

# Definiranje driver, options and service
chrome_options = Options()
chrome_options.add_argument("--disable-search-engine-choice-screen")
service = Service('chromedriver-win64/chromedriver.exe')
driver = webdriver.Chrome(options=chrome_options ,service=service)

# Učitavanje web stranice
driver.get('https://demoqa.com/login')

# Lociranje username, password and login tipku
username_polje = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'userName')))
password_polje = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'password')))
login_tipka = driver.find_element(By.ID, 'login')

# Ispunjavanje username i password, zatim click tipku
username_polje.send_keys('PythonStudent')
password_polje.send_keys('PythonStudent123***')
driver.execute_script("arguments[0].click();", login_tipka )

# Lociranje Elements dropdown i Text Box
elements = (WebDriverWait(driver, 10).
            until(EC.visibility_of_element_located((By.XPATH, '//*[@id="app"]/div/div/div/div[1]/div/div/div[1]/span/div'))))
elements.click()

text_box = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'item-0')))
text_box.click()

# Lociranje form polja i submit tipku
fullname_polje = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'userName')))
email_polje = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'userEmail')))
current_address_polje = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'currentAddress')))
permanent_address_polje = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'permanentAddress')))
submit_tipka = driver.find_element(By.ID, 'submit')



# Popunjavanje form polja
fullname_polje.send_keys('Roman Vlajić')
email_polje.send_keys('roman.vlajic@gmail.com')
current_address_polje.send_keys('Tratinčica 1, Zagreb')
permanent_address_polje.send_keys('Tratinčica 1, Zagreb')
driver.execute_script("arguments[0].click();", submit_tipka )


input("Press Enter to close the browser")
driver.quit()


# https://www.selenium.dev/documentation/webdriver/
# https://selenium-python.readthedocs.io/
# https://demoqa.com/login