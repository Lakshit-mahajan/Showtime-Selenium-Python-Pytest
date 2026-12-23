from re import X

from modules import *
from Page_object_model import Show_time_01_Book_two_seats_with_card_and_Otp

def P2_cancel_a_booking(driver,url,city,movie_name,full_name,email,phone,card_number,exp,cvv,otp):

    Show_time_01_Book_two_seats_with_card_and_Otp.P1_Book_two_seats_with_card_and_Otp(driver,url,city,movie_name,full_name,email,phone,card_number,exp,cvv,otp)
    wait = WebDriverWait(driver,4)
    driver.find_element(By.XPATH,"//a[text()='My bookings']").click()
    booking = driver.find_element(By.XPATH,"//li[@data-testid='booking-card']/dl/div[1]/dd").text
    driver.find_element(By.XPATH,"//button[text()='Cancel booking']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@data-testid='cancel-dialog']/p")))
    driver.find_element(By.XPATH,"//button[@data-testid='confirm-cancel']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@data-testid='cancel-toast']")))
    text = driver.find_element(By.XPATH,"//div[@data-testid='cancel-toast']").text
    assert f"Booking {booking} cancelled. A refund of" in text

    


