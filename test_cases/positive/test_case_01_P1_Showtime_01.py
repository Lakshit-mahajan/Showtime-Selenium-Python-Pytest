from modules import *
from Page_object_model import Show_time_01_Book_two_seats_with_card_and_Otp

data_file = r"C:\Users\ASUS\Downloads\python\Showtime\data_files\Show_time_01.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Showtime_01
@pytest.mark.parametrize("data",data_data)
def test_Showtime_01(browser_fixture,data):
    driver = browser_fixture
    test_ = Show_time_01_Book_two_seats_with_card_and_Otp

    test_.P1_Book_two_seats_with_card_and_Otp(driver,data["url"],data["city"],data["movie_name"],data["full_name"],data["email"],data["phone"],data["card_number"],data["exp"],data["cvv"],data["otp"])