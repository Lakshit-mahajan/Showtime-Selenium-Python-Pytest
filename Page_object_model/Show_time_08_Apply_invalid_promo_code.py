from modules import *


def P2_Apply_Invalid_promo_code(driver,url,city,movie_name,coupon):
    driver.get(url)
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
    assert "Invalid promo code" in message