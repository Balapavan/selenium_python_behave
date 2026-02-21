import logging
import allure
from behave import *
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from features.pages.amazon_search_page import amazon_search


@given(u'Open Amazon page "https://www.amazon.in/"')
def step_navigate_to_page(context):
    context.driver.get("https://www.amazon.in/")
    print(context.driver.title)
    


@when(u'Enter {search_value} product in search')
def step_enter_search(context, search_value):
    search = amazon_search(context.driver)
    search.search_product(search_value)

@then(u'identify the list of products')
def list_of_products(context):
    amazon = amazon_search(context.driver)
    products = amazon.list_of_products()
    print(f'{products} :- Products ')
    logging.info(f'{products} :- Products ')
    assert products



    