from modules import *
from Page_object_model import Show_time_16_hold_timer_expiry_and_re_book

data_file = r"C:\Users\ASUS\Downloads\python\Showtime\data_files\Show_time_16.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Showtime_16
@pytest.mark.parametrize("data",data_data)
def test_hold_timer_expires_and_re_book(browser_fixture,data):
    driver = browser_fixture
    test_ = Show_time_16_hold_timer_expiry_and_re_book
    test_.P2_hold_timer_expiry_and_re_book(driver,data["url"],data["city"],data["movie_name"],data["full_name"],data["email"],data["phone"],data["card_number"],data["exp"],data["cvv"],data["otp"])