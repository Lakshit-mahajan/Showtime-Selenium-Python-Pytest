from modules import *



def P1_pay_by_UPI_then_cancel(driver,url,city,movie_name,full_name,email,phone,upi_id):
    action = ActionChains(driver)
    wait = WebDriverWait(driver,5)
    driver.get(url)
    s = Select(driver.find_element(By.ID,"city-select"))
    s.select_by_value(city)
    driver.find_element(By.XPATH,"//span[text()='Tomorrow']").click()
    
    movies_ = driver.find_elements(By.XPATH,"//ul[@data-testid='movie-list']/li")
    for movie in movies_:
            if movie.find_element(By.XPATH,"div/div/h2/a").text == movie_name:
                if movie.find_element(By.XPATH,"div/div[4]/div/div/div/button").is_enabled():
                     movie.find_element(By.XPATH,"div/div[4]/div/div/div/button").click()
    
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//p[text()='Screen this way']")))
    
    seats = driver.find_elements(By.XPATH,"//div[@data-testid='tier-prime']/div/button")
    i = 0
    for seat in seats:
            if seat.is_enabled():
                seat.click()
                i= i+1
                if i == 2:
                    break
    
    driver.find_element(By.XPATH,"//button[text()='Proceed to checkout']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//h1[text()='Checkout']")))
    driver.find_element(By.ID,"contact-name").send_keys(full_name)
    driver.find_element(By.ID,"contact-email").send_keys(email)
    driver.find_element(By.ID,"contact-phone").send_keys(phone)
    action.scroll_to_element(driver.find_element(By.XPATH,"//button[@data-testid='pay-upi']")).perform()
    driver.find_element(By.XPATH,"//button[@data-testid='pay-upi']").click()
    driver.find_element(By.ID,"upi-id").send_keys(upi_id)
    driver.find_element(By.XPATH,"//input[@data-testid='accept-terms']").click()
    driver.find_element(By.XPATH,"//button[@type='submit']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@data-testid='booking-success']")))
    ticket = driver.find_element(By.XPATH,"//dd[@data-testid='booking-ref']").text
    driver.find_element(By.XPATH,"//a[text()='My bookings']").click()
    total_upcoming_before = driver.find_elements(By.XPATH,"//div[@data-app='showtime-tickets']/div[2]/div/ul/li")
    booking = driver.find_element(By.XPATH,"//li[@data-testid='booking-card']/dl/div[1]/dd").text
    driver.find_element(By.XPATH,"//button[text()='Cancel booking']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@data-testid='cancel-dialog']/p")))
    driver.find_element(By.XPATH,"//button[@data-testid='confirm-cancel']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@data-testid='cancel-toast']")))
    text = driver.find_element(By.XPATH,"//div[@data-testid='cancel-toast']").text
    assert f"Booking {booking} cancelled. A refund of" in text   
    total_upcoming_after =  driver.find_elements(By.XPATH,"//div[@data-app='showtime-tickets']/div[2]/div/ul/li")
    assert (len(total_upcoming_before)-1) == (len(total_upcoming_after))
    

