import logging
import allure
from behave import *
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from features.pages.behave_doc_page import BehaveDocPage

@given(u'open the browser')
def step_impl(context):
    print("Opening the browser...")
    print("Excel data in context:", context.excel_data)  # Debug print to check if Excel data is loaded
    '''options = Options()
    options.add_argument('--start-maximized')
    context.driver = webdriver.Edge(options=options)
    context.driver.implicitly_wait(10)'''
    logging.info("Browser opened successfully")

@when(u'I navigate to "https://behave.readthedocs.io/en/latest/"')
def step_impl(context):
    context.driver.get("https://behave.readthedocs.io/en/latest/")
    #context.driver.find_element(By.XPATH, "//h1[contains(text(),'Behave - BDD Testing Framework for Python')]") 

@then(u'I should see the title "{title}"')
def step_impl(context, title):
    actual_title = context.driver.title
    print("Page title is:", actual_title)
    expected_title = title.strip()  # Get the expected title from the feature file
    if actual_title == expected_title:
        print("Title is correct:", actual_title)
    else:
        raise AssertionError(f"Expected title '{expected_title}', but got '{actual_title}'")

@then(u'Enter this value in search "{search_value}"')
def step_impl_search(context, search_value):
    allure.title("Dynamic Tittle for Search Step")
    #search_box = context.driver.find_element(By.XPATH, "//input[@class='sidebar-search']")
    #search_box.send_keys(search_value)
    #input_value = search_box.get_attribute('value')  # Get the value entered in the search box
    #print("Search value entered:", input_value)
    print("Entering search value:", search_value)
    behave_doc_page = BehaveDocPage(context.driver)
    behave_doc_page.enter_search_value(search_value)


@when(u'I click on Install button')
def step_impl_install_click(context):
    #install_button = context.driver.find_element(By.LINK_TEXT, "Installation")
    #install_button.click()
    #wait = WebDriverWait(context.driver, 10)
    #wait.until(EC.presence_of_element_located((By.XPATH, "//p[text()='pip install behave']")))
    
    behave_doc_page = BehaveDocPage(context.driver)
    behave_doc_page.click_install_button()
    print("Clicked on Install button and navigated to Installation page")

@then(u'I should see install page title "{title}"')
def step_impl_install_title(context, title):
    actual_title = context.driver.title
    print("Page title after clicking Install is:", actual_title)
    expected_title = title.strip()  # Get the expected title from the feature file
    if actual_title == expected_title:
        print("Title is correct:", actual_title)
    else:
        raise AssertionError(f"Expected title '{expected_title}', but got '{actual_title}'")