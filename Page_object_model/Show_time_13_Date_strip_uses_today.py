from modules import *
from datetime import date




def P3_date_strip_uses_today(driver,url):
    day_only = date.today().day
    driver.get(url)
    wait = WebDriverWait(driver,4)
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@role='radiogroup']/button")))
    dates= driver.find_elements(By.XPATH,"//div[@role='radiogroup']/button")

    dates_list = []

    for l in dates:
        dates_list.append(int(l.find_element(By.XPATH,"span[2]").text))

    date_7 = dates_list[0] + 6

    assert (str(dates_list[0])) == str(day_only)
    assert "7" in str(len(dates_list))
    assert str(date_7) == str(dates_list[-1])
    