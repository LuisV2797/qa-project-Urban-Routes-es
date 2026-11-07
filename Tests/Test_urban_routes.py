from data import data
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from Pages.Urban_routes_page import UrbanRoutesPage

class TestUrbanRoutes:



    def setup_method(self):
       options =Options()
       options.set_capability("goog:loggingPrefs",{'performance':'ALL'})
       self.driver = webdriver.Chrome(service=Service(), options=options)
       self.driver.get(data.urban_routes_url)
       self.routes_page = UrbanRoutesPage(self.driver)


    def test_1_set_route(self):

        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        assert self.routes_page.get_from() == address_from
        assert self.routes_page.get_to() == address_to

    def test_2_select_comfort_tariff(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()

        assert self.routes_page.reader_comfort_icon_assert() == "Comfort"

    def test_3_add_phone_number(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_phone_number_button()
        self.routes_page.set_phone_number_field(data.phone_number)
        self.routes_page.click_next_button()
        self.routes_page.set_code_field()
        self.routes_page.click_submit_button()
        assert self.routes_page.get_phone_number_filled() == data.phone_number

    def test_4_add_credit_card(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_phone_number_button()
        self.routes_page.set_phone_number_field(data.phone_number)
        self.routes_page.click_next_button()
        self.routes_page.set_code_field()
        self.routes_page.click_submit_button()
        self.routes_page.click_creditcard_button()
        self.routes_page.click_add_credit_card_button()
        self.routes_page.set_add_credit_number_field(data.card_number)
        self.routes_page.set_credit_card_code_field(data.card_code)
        self.routes_page.click_submit_credit_card_button()
        self.routes_page.click_close_credit_card_button_form()
        assert self.routes_page.set_payment_method_added_assert() == "Tarjeta"

    def test_5_message_driver(self):
       address_from = data.address_from
       address_to = data.address_to
       self.routes_page.set_route(address_from, address_to)
       self.routes_page.click_request_taxi_button()
       self.routes_page.click_comfort_icon()
       self.routes_page.click_phone_number_button()
       self.routes_page.set_phone_number_field(data.phone_number)
       self.routes_page.click_next_button()
       self.routes_page.set_code_field()
       self.routes_page.click_submit_button()
       self.routes_page.click_creditcard_button()
       self.routes_page.click_add_credit_card_button()
       self.routes_page.set_add_credit_number_field(data.card_number)
       self.routes_page.set_credit_card_code_field(data.card_code)
       self.routes_page.click_submit_credit_card_button()
       self.routes_page.click_close_credit_card_button_form()
       self.routes_page.set_message_field(data.message_for_driver)
       assert self.routes_page.get_message_field_assert() == data.message_for_driver

    def test_6_request_blanket(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_blanket_and_napkin()
        assert self.routes_page.get_blanket_and_napkin_assert() is True

    def test_7_icecream_selection(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_icecream_counter_button(2)
        assert self.routes_page.get_icecream_counter_value() == "2"

    def test_8_modal_for_a_taxi(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_phone_number_button()
        self.routes_page.set_phone_number_field(data.phone_number)
        self.routes_page.click_next_button()
        self.routes_page.set_code_field()
        self.routes_page.click_submit_button()
        self.routes_page.click_creditcard_button()
        self.routes_page.click_add_credit_card_button()
        self.routes_page.set_add_credit_number_field(data.card_number)
        self.routes_page.set_credit_card_code_field(data.card_code)
        self.routes_page.click_submit_credit_card_button()
        self.routes_page.click_close_credit_card_button_form()
        self.routes_page.click_request_taxi_now_button()
        detail_of_order = self.routes_page.get_detail_of_order()
        assert detail_of_order.is_displayed()


    def teardown_method(self):
        self.driver.quit()
