from modules import *


def P2_sold_out_and_started_shows(driver,url):
    driver.get(url)
    wait = WebDriverWait(driver,4)
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//button[@data-status='started']")))
    started = driver.find_elements(By.XPATH,"//button[@data-status='started']")
    soldout = driver.find_elements(By.XPATH,"//button[@data-status='soldout']")
    status = True

    for buttons in started:
        if buttons.is_enabled():
            status = False
            break
    
    for buttons in soldout:
        if buttons.is_enabled():
            status = False
            break

    assert status == True
