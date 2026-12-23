from modules import *
from Page_object_model import Show_time_07_wrong_otp

data_file = r"C:\Users\ASUS\Downloads\python\Showtime\data_files\Show_time_07.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Showtime_07
@pytest.mark.parametrize("data",data_data)
def test_wrong_otp(browser_fixture,data):
    driver = browser_fixture
    test_ = Show_time_07_wrong_otp
    test_.P1_wrong_otp(driver,data["url"],data["city"],data["movie_name"],data["full_name"],data["email"],data["phone"],data["card_number"],data["exp"],data["cvv"],data["otp"])