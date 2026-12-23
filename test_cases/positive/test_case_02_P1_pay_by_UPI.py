from modules import *
from Page_object_model import Show_time_02_pay_by_upi

data_file = r"C:\Users\ASUS\Downloads\python\Showtime\data_files\Show_time_02.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Showtime_02
@pytest.mark.parametrize("data",data_data)
def test_Showtime_02(browser_fixture,data):
    driver = browser_fixture
    test_ = Show_time_02_pay_by_upi
    test_.P1_pay_by_UPI(driver,data["url"],data["city"],data["movie_name"],data["full_name"],data["email"],data["phone"],data["upi_id"])
