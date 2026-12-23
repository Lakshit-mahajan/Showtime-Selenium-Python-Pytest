from modules import *
from Page_object_model import Show_time_04_filter_movies

data_file = r"C:\Users\ASUS\Downloads\python\Showtime\data_files\Show_time_04.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Showtime_04
@pytest.mark.parametrize("data",data_data)
def test_Showtime_02(browser_fixture,data):
    driver = browser_fixture
    test_ = Show_time_04_filter_movies
    test_.P2_filter_movies(driver,data["url"],data["language"],data["movie_name"])