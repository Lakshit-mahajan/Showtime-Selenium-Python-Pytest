from modules import *


def P2_Firstshow_on_repeat_booking(driver,url,city,movie_name,full_name,email,phone,card_number,exp,cvv,otp,coupon):
    action = ActionChains(driver)
    wait = WebDriverWait(driver,5)
    driver.get(url)
    driver.implicitly_wait(4) 
    s = Select(driver.find_element(By.ID,"city-select"))
    s.select_by_value(city)
    driver.find_element(By.XPATH,"//span[text()='Tomorrow']").click()
    action.scroll_by_amount(0,400).perform()

    movies_ = driver.find_elements(By.XPATH,"//ul[@data-testid='movie-list']/li")
    for movie in movies_:
        if movie.find_element(By.XPATH,"div/div/h2/a").text == movie_name:
            buttons = movie.find_elements(By.XPATH,"div/div[4]/div/div/div/button")
            for btn in buttons:
                if btn.is_enabled():
                    btn.click()
                    break
        break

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
    driver.find_element(By.ID,"ticket-card-number").send_keys(card_number)
    driver.find_element(By.ID,"ticket-card-expiry").send_keys(exp)
    driver.find_element(By.ID,"ticket-card-cvv").send_keys(cvv)
    driver.find_element(By.XPATH,"//input[@data-testid='accept-terms']").click()
    driver.find_element(By.XPATH,"//button[@type='submit']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//input[@data-testid='otp-input']")))
    driver.find_element(By.XPATH,"//input[@data-testid='otp-input']").send_keys(otp)
    driver.find_element(By.XPATH,"//button[text()='Verify & pay']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@data-testid='booking-success']")))
    driver.find_element(By.XPATH,"//a[text()='Movies']").click()

    s_city = Select(driver.find_element(By.ID,"city-select"))
    s_city.select_by_value(city)
    driver.find_element(By.XPATH,"//span[text()='Tomorrow']").click()

    movies_list = driver.find_elements(By.XPATH,"//ul[@data-testid='movie-list']/li")

    for movie in movies_list:
        if movie.find_element(By.XPATH,"div/div/h2/a").text == movie_name:
            buttons = movie.find_elements(By.XPATH,"div/div[4]/div/div/div[2]/button")
            for btn in buttons:
                if btn.is_enabled():
                    btn.click()
                    break

    wait = WebDriverWait(driver,4)
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@data-testid='tier-prime']")))
    seats = driver.find_elements(By.XPATH,"//div[@data-testid='tier-prime']/div/button")

    i = 0
    for seat in seats:
        if seat.is_enabled():
            seat.click()
            i = i+1
            if i==4:
                break            

    driver.find_element(By.XPATH,"//button[text()='Proceed to checkout']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//input[@placeholder='Promo code']")))
    driver.find_element(By.XPATH,"//input[@placeholder='Promo code']").send_keys(coupon)
    driver.find_element(By.XPATH,"//button[text()='Apply']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//p[@data-testid='promo-message']")))
    message = driver.find_element(By.XPATH,"//p[@data-testid='promo-message']").text
    assert "FIRSTSHOW is only valid on your first booking" in message