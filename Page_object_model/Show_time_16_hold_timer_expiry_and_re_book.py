from modules import *



def P2_hold_timer_expiry_and_re_book(driver,url,city,movie_name,full_name,email,phone,card_number,exp,cvv,otp):
    driver.get(url)
    wait = WebDriverWait(driver,4)
    wait.until(expected_conditions.visibility_of_element_located((By.ID,"city-select")))
    s_city = Select(driver.find_element(By.ID,"city-select"))
    s_city.select_by_value(city)
    driver.find_element(By.XPATH,"//span[text()='Tomorrow']").click()

    movies_list = driver.find_elements(By.XPATH,"//ul[@data-testid='movie-list']/li")

    for movie in movies_list:
        if movie.find_element(By.XPATH,"div/div/h2/a").text == movie_name:
            if movie.find_element(By.XPATH,"div/div[4]/div/div/div[2]/button").is_enabled():
                movie.find_element(By.XPATH,"div/div[4]/div/div/div[2]/button").click()

    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@data-testid='tier-prime']")))

    seats_button = driver.find_elements(By.XPATH,"//div[@data-testid='tier-prime']/div/button")
    i = 0
    for button in seats_button:
        if button.is_enabled():
            button.click()
            i = i+1
            if i==2:
                break
    driver.find_element(By.XPATH,"//button[text()='Proceed to checkout']").click()

    wait2 = WebDriverWait(driver,310)
    wait2.until(expected_conditions.visibility_of_element_located((By.XPATH,"//button[@data-testid='reselect-seats']")))
    text = driver.find_element(By.XPATH,"//p[text()='The seats have been released. Please pick them again.']").text
    expected_text = "The seats have been released. Please pick them again."
    driver.find_element(By.XPATH,"//button[@data-testid='reselect-seats']").click()

    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@data-testid='tier-prime']/div/button")))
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
    driver.find_element(By.ID,"ticket-card-number").send_keys(card_number)
    driver.find_element(By.ID,"ticket-card-expiry").send_keys(exp)
    driver.find_element(By.ID,"ticket-card-cvv").send_keys(cvv)
    driver.find_element(By.XPATH,"//input[@data-testid='accept-terms']").click()
    driver.find_element(By.XPATH,"//button[@type='submit']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//input[@data-testid='otp-input']")))
    driver.find_element(By.XPATH,"//input[@data-testid='otp-input']").send_keys(otp)
    driver.find_element(By.XPATH,"//button[text()='Verify & pay']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@data-testid='booking-success']")))
    ticket = driver.find_element(By.XPATH,"//dd[@data-testid='booking-ref']").text
    assert(expected_text == text)
    assert "ST" in ticket

    