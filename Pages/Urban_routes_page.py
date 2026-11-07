from pygments.styles.dracula import comment
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys
from Utils.Retrive_code import retrieve_phone_code

class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    request_taxi_button = (By. CSS_SELECTOR, '.button.round')
    comfort_icon = (By.XPATH, '//div[@class="tcard-title" and text()="Comfort"]')
    comfort_icon_assert =(By.CSS_SELECTOR, '.tcard.active .tcard-title')
    phone_number_button =(By.CSS_SELECTOR, '.np-button')
    phone_number_field =(By.ID, 'phone')
    phone_number_filled =(By.CSS_SELECTOR, '.np-text')
    phone_next_button =(By.CSS_SELECTOR, '.button.full')
    phone_code_field =(By.ID, 'code')
    phone_submit_button =(By. XPATH, '//button[@class="button full" and text()="Confirmar"]')
    credit_card_button = (By.XPATH, "//div[@class='pp-value-text']")
    credit_card_add_button = (By.XPATH, '//div[@class="pp-title" and text()="Agregar tarjeta"]')
    credit_card_number_field = (By.ID, 'number')
    credit_card_code_field = (By.CSS_SELECTOR, '#code.card-input')
    credit_card_submit_button = (By.XPATH, '//button[@class="button full" and text()="Agregar"]')
    close_credit_card_form = (By.CSS_SELECTOR, '.payment-picker.open .section.active .close-button')
    payment_method_assert = (By.XPATH, "//div[@class='pp-value-text' and text()='Tarjeta']")
    message_for_driver = (By.ID, 'comment')
    blanket_and_napkins_switch = (By.XPATH, "//div[contains(@class,'r-type-switch')]" "[.//div[@class='r-sw-label' and normalize-space()='Manta y pañuelos']]" "//span[contains(@class,'slider')]" )
    blanket_napkins_switch_assert = (By.XPATH, "//div[contains(@class,'r-type-switch')]" "[.//div[@class='r-sw-label' and normalize-space()='Manta y pañuelos']]" "//input[@type='checkbox']" )
    icecream_counter = (By.XPATH, "//div[contains(@class,'r-type-counter')]" "[.//div[contains(@class,'r-counter-label') and normalize-space()='Helado']]" "//div[contains(@class,'counter-plus')]")
    icecream_counter_value = (By.XPATH, "//div[contains(@class,'r-type-counter')]" "[.//div[contains(@class,'r-counter-label') and normalize-space()='Helado']]" "//div[contains(@class,'counter-value')]")
    request_taxi_now_button = (By.CLASS_NAME, "smart-button-secondary")
    order_progress_details = (By.CSS_SELECTOR, "div.order-body")
    detail_of_order = (By.CSS_SELECTOR, "div.order.shown")



    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    def set_from(self, from_address):
        self.wait.until(
            EC.presence_of_element_located(self.from_field)
        ).send_keys(from_address)

    def set_to(self, to_address):
        self.wait.until(
            EC.visibility_of_element_located(self.to_field)
        ).send_keys(to_address)



    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def set_route(self, adress_from, adress_to):
        self.set_from(adress_from)
        self.set_to(adress_to)

    def get_request_taxi_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.request_taxi_button)
        )

    def click_request_taxi_button(self):
        self.get_request_taxi_button().click()

    def get_comfort_icon(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.comfort_icon)
        )
    def click_comfort_icon(self):
        self.get_comfort_icon().click()

    def get_comfort_icon_assert(self):
        return self.wait.until(
            EC.presence_of_element_located(self.comfort_icon_assert)
        )
    def reader_comfort_icon_assert(self):
        comfort_tariff = self.get_comfort_icon_assert().text
        return comfort_tariff

    # 3 - Phone number

    def get_phone_number_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.phone_number_button)
        )
    def click_phone_number_button(self):
        self.get_phone_number_button().click()

    def set_phone_number_field(self, phone_number):
            self.wait.until(
                EC.visibility_of_element_located(self.phone_number_field)
            ).send_keys(phone_number)
    def get_phone_number_assert(self):
            return self.driver.find_element(*self.phone_number_field).get_property('value')

    def get_next_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.phone_next_button)
        )
    def click_next_button(self):
        self.get_next_button().click()

    def get_code_field(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.phone_code_field)
        )
    def click_code_field(self):
        self.get_code_field().click()
    def set_code_field(self):
        self.wait.until(
            EC.visibility_of_element_located(self.phone_code_field)
        ).send_keys(retrieve_phone_code(self.driver))

    def get_submit_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.phone_submit_button)
        )
    def click_submit_button(self):
        self.get_submit_button().click()

    def get_phone_number_filled(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.phone_number_filled)
        ).text

# 4 Test Credit Card Field

    def get_creditcard_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.credit_card_button)
        )

    def click_creditcard_button(self):
        self.get_creditcard_button().click()

    def get_add_credit_card_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.credit_card_add_button)
        )

    def click_add_credit_card_button(self):
        self.get_add_credit_card_button().click()

    def set_add_credit_number_field(self, card_number):
        self.wait.until(
            EC.visibility_of_element_located(self.credit_card_number_field)
        ).send_keys(card_number)

    def set_add_credit_card_number_assert(self):
        return self.driver.find_element(*self.credit_card_number_field).get_property('value')

    def set_credit_card_code_field(self, card_code):
        self.wait.until(
            EC.visibility_of_element_located(self.credit_card_code_field)
        ).send_keys(card_code, Keys.TAB)

    def set_credit_card_code_assert(self):
        return self.driver.find_element(*self.credit_card_code_field).get_property('value')

    def get_submit_credit_card_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.credit_card_submit_button)
        )

    def click_submit_credit_card_button(self):
        self.get_submit_credit_card_button().click()

    def get_close_credit_card_button_form(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.close_credit_card_form)
        )

    def click_close_credit_card_button_form(self):
        self.get_close_credit_card_button_form().click()

    def set_payment_method_added_assert(self):
        return self.driver.find_element(*self.payment_method_assert).text

#5 Message for driver


    def set_message_field(self, message):
        self.wait.until(
            EC.visibility_of_element_located(self.message_for_driver)
        ).send_keys(message)

    def get_message_field_assert(self):
        return self.driver.find_element(*self.message_for_driver).get_property('value')

#6 Manta y pañuelo

    def get_blanket_and_napkin(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.blanket_and_napkins_switch)
        )

    def click_blanket_and_napkin(self):
        self.get_blanket_and_napkin().click()

    def get_blanket_and_napkin_assert(self):
        return self.driver.find_element(
            *self.blanket_napkins_switch_assert
        ).is_selected()


#7 Pedir 2 helados

    def get_icecream_counter_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.icecream_counter)
        )

    def click_icecream_counter_button(self, quantity):
        for _ in range(quantity):
            self.get_icecream_counter_button().click()

    def get_icecream_counter_value(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                self.icecream_counter_value
            )
        ).text

#8 Modal para buscar un taxi

    def get_request_taxi_now_button(self):
        return self.wait.until(EC.presence_of_element_located(self.request_taxi_now_button))

    def click_request_taxi_now_button(self):
        self.get_request_taxi_now_button().click()

    def get_order_progress_details(self):
        return self.wait.until(EC.presence_of_element_located(self.order_progress_details))

    def get_detail_of_order(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.detail_of_order)
        )