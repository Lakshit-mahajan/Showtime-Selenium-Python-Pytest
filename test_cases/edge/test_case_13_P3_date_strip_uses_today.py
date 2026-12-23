from modules import *
from Page_object_model import Show_time_13_Date_strip_uses_today

data_file = r"C:\Users\ASUS\Downloads\python\Showtime\data_files\Show_time_12.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Showtime_13
@pytest.mark.parametrize("data",data_data)
def test_date_strip_uses_today(browser_fixture,data):
    driver = browser_fixture
    test_ = Show_time_13_Date_strip_uses_today
    test_.P3_date_strip_uses_today(driver,data["url"])
