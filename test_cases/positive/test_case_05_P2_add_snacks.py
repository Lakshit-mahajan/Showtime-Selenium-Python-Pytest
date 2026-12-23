from modules import *
from Page_object_model import Show_time_05_add_snacks



data_file = r"C:\Users\ASUS\Downloads\python\Showtime\data_files\Show_time_05.json"

with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Showtime_05
@pytest.mark.parametrize("data",data_data)
def test_add_snacks(browser_fixture,data):
    driver = browser_fixture
    test_ = Show_time_05_add_snacks
    test_.P2_Add_snacks(driver,data["url"],data["city"],data["movie_name"])

