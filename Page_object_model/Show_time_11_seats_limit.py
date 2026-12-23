from re import X

from modules import *



def P1_seat_limit(driver,url,city,movie_name):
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
            if i==9:
                break

    if i==9:
        error = driver.find_element(By.XPATH,"//p[@data-testid='seat-limit-error']").text

    total_selected = driver.find_elements(By.XPATH,"//button[@data-status='selected']")
    expected_error= "You can select at most 8 seats."
    assert "8" in str(len(total_selected))
    assert expected_error == error
    
