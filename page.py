from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys
import time
import data

class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    #LOCALIZADORES
    #preuba 2
    button_reservar = (By.XPATH, '//button[text()= "Pedir un taxi"]')
    option_card_comfort = (By.XPATH, '//div[@class="tcard-title" and text()= "Comfort"]')
    option_comfort = (By.CSS_SELECTOR, ".tcard.active .tcard-title")

    #prueba 3
    phone_field=(By.XPATH, '//div[@class="np-text" and text()= "Número de teléfono"]')
    phone_input=(By.ID, "phone")

    #Prueba 4
    payment_button = (By.XPATH, '//div[@class="pp-text" and text()= "Método de pago"]')
    payment_method_add = (By.XPATH, '//div[@class="pp-title" and text()= "Agregar tarjeta"]')
    card_number_input=(By.ID, 'number')
    card_code_input = (By.CSS_SELECTOR, "#code.card-input")
    button_add_payment_method=(By.XPATH, '//button[text()= "Agregar"]')
    payment_method_checkmark = (By.XPATH, '//span[@class="checkmark"]')

    #Prueba 5
    comment_driver = (By.ID, 'comment')

    #Prueba 6
    blanket_switch = (By.CSS_SELECTOR, 'span.slider.round')
    blanket_switch_input = (By.CSS_SELECTOR, 'input.switch-input')

    #Prueba 7
    ice_cream_plus_button = (By.XPATH, '//div[@class="r-counter-container"][.//div[@class= "r-counter-label" and normalize-space()="Helado"]]//div[@class="counter-plus" and text()="+"]')
    counter_ice_cream = (By.XPATH, '//div[@class="r-counter-container"][.//div[@class= "r-counter-label" and normalize-space()="Helado"]]//div[@class="counter-value"]')

    #Prueba 8
    button_next_phone = (By.XPATH, '//button[@class="button full" and normalize-space()="Siguiente"]')
    code_input = (By.ID, 'code')
    button_confirm_phone = (By.XPATH, '//button[@class="button full" and normalize-space()="Confirmar"]')
    button_order_taxi = (By.XPATH, '//button[@class="smart-button"]')
    #Cerrar ventana de tarjeta
    button_x_payment=(By.XPATH, '//div[@class="payment-picker open"]//div[@class="modal"]//div[@class="section active"]//button[@class="close-button section-close"]')
    order_modal = (By.CLASS_NAME, 'order-body')

###########################################################################################################
    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        #es una espera
        field_from = WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(self.from_field))
        field_from.send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def set_route(self, address_from, address_to): #escribir direcciones desde y hasta
        self.set_from(address_from)
        self.set_to(address_to)

    #prueba 2
    def click_button_reservar(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.button_reservar)).click()

    def click_option_comfort(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.option_card_comfort)).click()

    def get_option_comfort(self):
        return self.driver.find_element(*self.option_comfort).text

    #Prueba 3
    def click_phone_field(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.phone_field)).click()

    def set_phone_number(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.presence_of_element_located(self.phone_input)).send_keys(data.phone_number)

    def get_phone_number(self):
        return self.driver.find_element(*self.phone_input).get_attribute('value')

    #Prueba 4
    def click_payment_button(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.payment_button)).click()

    def click_payment_method_add(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.payment_method_add)).click()

    def set_card_number(self):
        card_number_field = WebDriverWait(self.driver, 5).until(expected_conditions.presence_of_element_located(self.card_number_input))
        card_number_field.send_keys(data.card_number)
        card_number_field.send_keys(Keys.TAB)

    def set_card_code(self):
        card_code_field = WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.card_code_input))
        card_code_field.send_keys(data.card_code)
        card_code_field.send_keys(Keys.TAB)
        #WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.card_code_input)).send_keys(data.card_code)

    def click_add_payment_method(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.button_add_payment_method)).click()

    def get_payment_method_checkmark(self):
        return WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(self.payment_method_checkmark))

    #Prueba 5
    def set_comment_driver(self):
        comment_driver_field= WebDriverWait(self.driver, 5).until(EC.presence_of_element_located(self.comment_driver))
        comment_driver_field.send_keys(data.message_for_driver)

    def get_driver_comment(self):
        return self.driver.find_element(*self.comment_driver).get_attribute('value')

    #Prueba 6
    def set_blanket_and_tissues(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.blanket_switch)).click()

    def get_blanket_attribute(self):
        return self.driver.find_element(*self.blanket_switch_input).get_attribute('checked')

    #Prueba 7
    def click_add_ice_cream(self):
        for i in range(2):
            time.sleep(1)
            WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.ice_cream_plus_button)).click()

    def get_counter_ice_cream(self):
        return self.driver.find_element(*self.counter_ice_cream).text

    #Prueba 8
    def click_next_button_phone(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.button_next_phone)).click()

    def set_phone_code(self, coodee):
        phone_code_field = WebDriverWait(self.driver, 5).until(expected_conditions.presence_of_element_located(self.code_input))
        phone_code_field.send_keys(coodee)

    def click_confirm_button_phone(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.button_confirm_phone)).click()

    def click_order_taxi(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.button_order_taxi)).click()

    def click_x_button_payment(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.button_x_payment)).click()

    def wait_for_order_modal(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(self.order_modal))
        return self.driver.find_element(*self.order_modal).is_displayed()
