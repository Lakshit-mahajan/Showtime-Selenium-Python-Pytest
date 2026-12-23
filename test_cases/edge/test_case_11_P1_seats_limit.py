from modules import *
from Page_object_model import Show_time_11_seats_limit

data_file = r"C:\Users\ASUS\Downloads\python\Showtime\data_files\Show_time_11.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Showtime_11
@pytest.mark.parametrize("data",data_data)
def test_seats_limit(browser_fixture,data):
    driver = browser_fixture
    test_ = Show_time_11_seats_limit
    test_.P1_seat_limit(driver,data["url"],data["city"],data["movie_name"])