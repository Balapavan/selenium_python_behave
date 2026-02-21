from selenium.webdriver.common.by import By
from utils.ui_actions import ui_actions
import time
class amazon_search(ui_actions):
    def __init__(self, driver):
        super().__init__(driver)
    
    search_box = (By.XPATH, "//input[@id='twotabsearchtextbox']")
    search_button = (By.XPATH, "//input[@type='submit']")
    products_locator = "//div[@role='listitem']"

    def search_product(self,search_input):
        ui_actions.send_keys(self, self.search_box, search_input)
        ui_actions.click(self, self.search_button)

    def list_of_products(self):
        time.sleep(15)

        products = ui_actions.find_elements_xpath(self, self.products_locator, timeout= 60)
        if products:
            print(f'{len(products)} - Products are displayed')
            return len(products)
        else:
            return None
        
    

    