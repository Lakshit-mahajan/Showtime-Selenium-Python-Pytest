from modules import *
from Page_object_model import Show_time_10_soldout_and_started_shows
data_file = r"C:\Users\ASUS\Downloads\python\Showtime\data_files\Show_time_10.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Showtime_10
@pytest.mark.parametrize("data",data_data)
def test_sold_out_and_started_shows(browser_fixture,data):
    driver = browser_fixture
    test_ = Show_time_10_soldout_and_started_shows
    test_.P2_sold_out_and_started_shows(driver,data["url"])