from modules import *
from Page_object_model import Show_time_08_Apply_invalid_promo_code

data_file = r"C:\Users\ASUS\Downloads\python\Showtime\data_files\Show_time_08.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Showtime_08
@pytest.mark.parametrize("data",data_data)
def test_invalid_promo_code(browser_fixture,data):
    driver = browser_fixture
    test_ = Show_time_08_Apply_invalid_promo_code
    test_.P2_Apply_Invalid_promo_code(driver,data["url"],data["city"],data["movie_name"],data["coupon"])
