from re import X

from modules import *



def P2_hold_timer_expires(driver,url,city,movie_name):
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
    total_selected_before = driver.find_elements(By.XPATH,"//button[@data-status='selected']")
    driver.find_element(By.XPATH,"//button[text()='Proceed to checkout']").click()

    wait2 = WebDriverWait(driver,310)
    wait2.until(expected_conditions.visibility_of_element_located((By.XPATH,"//button[@data-testid='reselect-seats']")))

    text = driver.find_element(By.XPATH,"//p[text()='The seats have been released. Please pick them again.']").text
    expected_text = "The seats have been released. Please pick them again."
    driver.find_element(By.XPATH,"//button[@data-testid='reselect-seats']").click()
    total_selected_after = driver.find_elements(By.XPATH,"//button[@data-status='selected']")

    print(len(total_selected_before))
    assert "0" in str(len(total_selected_after))
    assert text == expected_text



    