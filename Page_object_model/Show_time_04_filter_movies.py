from modules import *



def P2_filter_movies(driver,url,language,movie_name):
    driver.get(url)
    driver.find_element(By.XPATH,"//button[@data-testid='genre-drama']").click()

    language_= Select(driver.find_element(By.XPATH,"//select[@data-testid='language-filter']"))
    language_.select_by_value(language)

    driver.find_element(By.XPATH,"//input[@type='search']").send_keys(movie_name)

    movies = driver.find_elements(By.XPATH,"//ul[@data-testid='movie-list']/li")

    if len(movies) == 1:
        for movie in movies:
            movie_name_actual = movie.find_element(By.XPATH,"div/div[1]/h2/a").text

    
    assert "1" in str(len(movies))
    assert movie_name == movie_name_actual
    time.sleep(10)
