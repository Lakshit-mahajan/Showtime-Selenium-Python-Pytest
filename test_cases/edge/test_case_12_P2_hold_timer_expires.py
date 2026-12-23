from modules import *
from Page_object_model import Show_time_12_hold_timer_expires

data_file = r"C:\Users\ASUS\Downloads\python\Showtime\data_files\Show_time_12.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Showtime_12
@pytest.mark.parametrize("data",data_data)
def test_hold_timer_expires(browser_fixture,data):
    driver = browser_fixture
    test_ = Show_time_12_hold_timer_expires
    test_.P2_hold_timer_expires(driver,data["url"],data["city"],data["movie_name"])