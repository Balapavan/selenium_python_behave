from selenium.webdriver.common.by import By
from utils.ui_actions import ui_actions

class BehaveDocPage(ui_actions):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
    search_box = (By.XPATH, "//input[@class='sidebar-search']")
    install_button = (By.LINK_TEXT, "Installation")

    def get_page_title(self):
        return self.driver.title
    
    def enter_search_value(self, search_value):
        ui_actions.send_keys(self, self.search_box, search_value)
    
    def click_install_button(self):
        ui_actions.click(self, self.install_button)