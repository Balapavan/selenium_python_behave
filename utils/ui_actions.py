from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import Select

class waits:
    def __init__(self, driver, timeout=30):
        self.driver = driver
        self.default_timeout = timeout
        self.wait = WebDriverWait(self.driver, self.default_timeout)

    def wait_for_element(self, locator, timeout=30) -> WebElement:
        return self.wait.until(EC.presence_of_element_located(locator))
        #return wait.until(EC.presence_of_element_located(locator))
    
    def wait_for_element_to_be_clickable(self, locator, timeout=30):
        #wait = WebDriverWait(self.driver, timeout)
        return self.wait.until(EC.element_to_be_clickable(locator))
    
    def wait_for_element_to_be_visible(self, locator, timeout=30) -> WebElement:
        #wait = WebDriverWait(self.driver, timeout)
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def wait_for_element_to_be_invisible(self, locator, timeout=30):
        #wait = WebDriverWait(self.driver, timeout)
        return self.wait.until(EC.invisibility_of_element_located(locator))
    
    def title_contains(self, title, timeout=30):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.title_contains(title))
    
    def title_is(self, title, timeout=30):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.title_is(title))
    
    def url_contains(self, url, timeout=30):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.url_contains(url))
    
    def url_is(self, url, timeout=30):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.url_to_be(url))
    
    def alert_is_present(self, timeout=30):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.alert_is_present())
    
    def frame_to_be_available_and_switch_to_it(self, locator, timeout=30):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.frame_to_be_available_and_switch_to_it(locator))
    
    def element_to_be_selected(self, locator, timeout=30):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_selected(locator))
    
    def any_of_locator(self, locators, timeout=30):
        wait = WebDriverWait(self.driver, timeout)
        locator_list = [EC.presence_of_element_located(locator) for locator in locators]
        return wait.until(EC.any_of(*locator_list))
    
    def all_of_locator(self, locators, timeout=30):
        wait = WebDriverWait(self.driver, timeout)
        locator_list = [EC.presence_of_element_located(locator) for locator in locators]
        return wait.until(EC.all_of(*locator_list))
    
    def custom_xpath(self, xpath, timeout=30):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
    
    def is_element_displayed(self, locator, timeout=30):
        wait = WebDriverWait(self.driver, timeout)
        element = wait.until(EC.presence_of_element_located(locator))
        return element.is_displayed()
    
    def is_element_enabled(self, locator, timeout=30):
        wait = WebDriverWait(self.driver, timeout)
        element = wait.until(EC.presence_of_element_located(locator))
        return element.is_enabled()
    
    def is_element_selected(self, locator, timeout=30):
        wait = WebDriverWait(self.driver, timeout)
        element = wait.until(EC.presence_of_element_located(locator))
        return element.is_selected()
    
    def is_element_present(self, locator, timeout=30):
        wait = WebDriverWait(self.driver, timeout)
        try:
            wait.until(EC.presence_of_element_located(locator))
            return True
        except:
            return False

    def find_elements(self, locator, timeout=30) -> list:
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_all_elements_located(locator))
    
    def find_elements_xpath(self, xpath, timeout=30) -> list:
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_all_elements_located((By.XPATH, xpath)))



class ui_actions(waits):
    def __init__(self, driver):
        super().__init__(driver)

    def click(self, locator):
        #print(f"Clicking on element with locator: {locator}")
        element = self.wait_for_element_to_be_clickable(locator)
        element.click()

    def send_keys(self, locator, text) -> bool:
        #print(f"Sending keys ...........")
        element = self.wait_for_element_to_be_visible(locator)
        element.clear()
        element.send_keys(text)
        get_text = element.get_attribute("value")
        return get_text == text
            

    def get_text(self, locator):
        element = self.wait_for_element_to_be_visible(locator)
        return element.text
    
    def get_attribute(self, locator, attribute):
        element = self.wait_for_element_to_be_visible(locator)
        return element.get_attribute(attribute)
    
    def select_dropdown(self, locator, value= None, index=None, visible_text=None):
        
        element = self.wait_for_element_to_be_visible(locator)
        select = Select(element)
        if value is not None:
            select.select_by_value(value)
        elif index is not None:
            select.select_by_index(index)
        elif visible_text is not None:
            select.select_by_visible_text(visible_text)
        else:
            raise ValueError("Please provide either value, index, or visible_text to select an option.")
        selected_option = select.first_selected_option.text
        if not selected_option:
            raise ValueError("No option is selected in the dropdown.")
        return selected_option

    def hover_over_element(self, locator):
        
        element = self.wait_for_element_to_be_visible(locator)
        actions = ActionChains(self.driver)
        actions.move_to_element(element).perform()
    def double_click(self, locator):
        element = self.wait_for_element_to_be_visible(locator)
        actions = ActionChains(self.driver)
        actions.double_click(element).perform()
    def right_click(self, locator):
        element = self.wait_for_element_to_be_visible(locator)
        actions = ActionChains(self.driver)
        actions.context_click(element).perform()
    def drag_and_drop(self, source_locator, target_locator):
        source_element = self.wait_for_element_to_be_visible(source_locator)
        target_element = self.wait_for_element_to_be_visible(target_locator)
        actions = ActionChains(self.driver)
        actions.drag_and_drop(source_element, target_element).perform()
    
    def scroll_to_element(self, locator):
        element = self.wait_for_element_to_be_visible(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
    
    def scroll_by_offset(self, x_offset, y_offset):
        self.driver.execute_script(f"window.scrollBy({x_offset}, {y_offset});")
    
    def scroll_to_top(self):
        self.driver.execute_script("window.scrollTo(0, 0);")
    
    def scroll_to_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    #Frames
    def switch_to_frame(self, locator):
        frame_element = self.wait_for_element_to_be_visible(locator)
        self.driver.switch_to.frame(frame_element)

    def switch_to_default_content(self):
        self.driver.switch_to.default_content()
    #Alerts
    def accept_alert(self):
        alert = self.alert_is_present()
        alert.accept()
    def dismiss_alert(self):
        alert = self.alert_is_present()
        alert.dismiss()
    def get_alert_text(self):
        alert = self.alert_is_present()
        return alert.text
    def send_keys_to_alert(self, text):
        alert = self.alert_is_present()
        alert.send_keys(text)

    def is_alert_present(self, timeout=30):
        wait = WebDriverWait(self.driver, timeout)
        try:
            wait.until(EC.alert_is_present())
            return True
        except:
            return False
    #radio buttons and checkboxes
    def select_checkbox(self, locator) -> bool:
        element = self.wait_for_element_to_be_visible(locator)
        if not element.is_selected():
            element.click()
            return element.is_selected()
        
    def deselect_checkbox(self, locator) -> bool:
        element = self.wait_for_element_to_be_visible(locator)
        if element.is_selected():
            element.click()
            return element.is_selected()
        
    def toggle_checkbox(self, locator):
        element = self.wait_for_element_to_be_visible(locator)
        element.click()

    
    def get_window_handles(self):
        return self.driver.window_handles
    def get_current_window_handle(self):
        return self.driver.current_window_handle
    def window_switch(self, window_name):
        self.driver.switch_to.window(window_name)
    def close_window(self):
        self.driver.close()
    def title(self):
        return self.driver.title
    
    def all_windows_details(self):
        windows = self.driver.window_handles
        parent_window = self.driver.current_window_handle
        window_titles = {}
        for window in windows:
            self.driver.switch_to.window(window)
            window_titles[window] = self.driver.title
        self.driver.switch_to.window(parent_window)
        return window_titles
    
    def refresh(self):
        self.driver.refresh()

    def page_source(self):
        return self.driver.page_source
    
    def url(self):
        return self.driver.current_url
    #Navigate functions
    def navigate_to(self, url):
        self.driver.navigate().to(url)
    def refresh_page(self):
        self.driver.navigate().refresh()
    def go_back(self):
        self.driver.navigate().back()
    def go_forward(self):
        self.driver.navigate().forward()

    
    