from re import X

from modules import *


def P2_Add_snacks(driver,url,city,movie_name):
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
    seats = driver.find_elements(By.XPATH,"//div[@data-testid='tier-prime']/div/button")

    i = 0
    for seat in seats:
        if seat.is_enabled():
            seat.click()
            i = i+1
            if i==4:
                break

    driver.find_element(By.XPATH,"//button[@data-testid='proceed-button']").click()

    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//button[@data-testid='snack-popcorn-inc']")))
    before_total = driver.find_element(By.XPATH,"//dd[@data-testid='summary-total']").text
    (before_total_) = before_total[1:]

    for i in range(0,3):
        driver.find_element(By.XPATH,"//button[@data-testid='snack-popcorn-inc']").click()
    after_total = driver.find_element(By.XPATH,"//dd[@data-testid='summary-total']").text
    (after_total_) = after_total[1:]

    assert True ==  driver.find_element(By.XPATH,"//dt[text()='Snacks']").is_displayed()
    assert float(after_total_) > float(before_total_)

    