from modules import *
from Page_object_model import Show_time_15_Pay_by_upi_then_cancel

data_file = r"C:\Users\ASUS\Downloads\python\Showtime\data_files\Show_time_14.json"
with open(data_file) as data_file_json:
    data_file_python = json.load(data_file_json)
    data_data = data_file_python["data"]

@pytest.mark.Showtime_14
@pytest.mark.parametrize("data",data_data)
def test_book_seats_with_card_and_OTP(browser_fixture,data):
    driver = browser_fixture
    test_ = Show_time_15_Pay_by_upi_then_cancel
    test_.P1_pay_by_UPI_then_cancel(driver,data["url"],data["city"],data["movie_name"],data["full_name"],data["email"],data["phone"],data["upi_id"])