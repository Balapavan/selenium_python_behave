import allure_behave
from allure_behave.formatter import AllureFormatter
import allure
from allure_commons.types import AttachmentType
from behave import fixture, use_fixture
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from utils.read_excel_json import ExcelReader
from datetime import datetime
import os
import sys
import re
from utils.override_behave_config import override_behave_config as override_config

'''
Types of Hooks in Behave
Behave provides these main hook functions inside environment.py (placed in your project root):

Hook Function	When It Runs
before_all(context)         	    Once before all tests start
after_all(context)	                Once after all tests finish
before_feature(context, feature)	Before each feature file
after_feature(context, feature)	    After each feature file
before_scenario(context, scenario)	Before each scenario
after_scenario(context, scenario)	After each scenario
before_step(context, step)	        Before each step
after_step(context, step)	        After each step
before_tag(context, tag)	        Before a scenario/feature with a specific tag
after_tag(context, tag)	            After a scenario/feature with a specific tag
'''




def before_all(context):
    context.excel_data = ExcelReader().excel_json("test_data//test_data.xlsx")
    current_date = datetime.now().strftime("%Y-%m-%d")
    results_dir = f"automation_results//{current_date}"
    
    if not os.path.exists(results_dir):
        os.makedirs(results_dir)
    context.allure_results = results_dir+"//allure-results"
    if not os.path.exists(context.allure_results):
        os.makedirs(context.allure_results)
    print("allure reports path is:", context.allure_results)
    override_config(context.allure_results)  # Override behave.ini settings for Allure output

    options = Options()
    options.add_argument('--start-maximized')
    context.driver = webdriver.Edge(options=options)
    context.driver.implicitly_wait(10)         

def after_all(context):
    context.driver.quit()

def before_scenario(context, scenario):
    allure.dynamic.description("Dynamic description v2")
    allure.dynamic.severity(allure.severity_level.CRITICAL)
    # apply default Allure labels/title/description for each scenario
    #allure.dynamic.title("Dynamic title set in before_scenario")
    #allure.dynamic.description("Dynamic description set in before_scenario")
    #allure.dynamic.label("Labels setup")
    #allure.dynamic.owner("Owner set in before_scenario")


    print(f"Starting scenario: {scenario.name}")

def after_scenario(context, scenario):
    # sanitize scenario name for filenames
    safe_name = re.sub(r"[^A-Za-z0-9_.-]", "_", scenario.name)
    allure.dynamic.severity(allure.severity_level.CRITICAL)
    # attach screenshot bytes to Allure for the current test
    allure.attach(context.driver.get_screenshot_as_png(), name=f"{safe_name}_after_scenario", attachment_type=AttachmentType.PNG)
    '''try:
        allure.attach(context.driver.get_screenshot_as_png(), name=f"{safe_name}_after_scenario", attachment_type=AttachmentType.PNG)
    except Exception:
        # fallback to using allure from allure_behave if needed
        try:
            print("Failed to attach screenshot using allure_commons, trying allure_behave...")
            allure_behave.attach(context.driver.get_screenshot_as_png(), name=f"{safe_name}_after_scenario", attachment_type=allure.attachment_type.PNG)
        except Exception:
            pass
    '''
    # Save a screenshot file to the per-run results directory
    print(f"Finished scenario: {scenario.name}")

def before_step(context, step):
    #context.driver.save_screenshot(f"{context.results_dir}\\{step.name}_before_step.png")  # Save a screenshot before each step
    #allure.attach(context.driver.get_screenshot_as_png(), name=f"{step.name}_before_step", attachment_type=allure.attachment_type.PNG)  # Attach screenshot to Allure report
    print(f"Starting step: {step.name}")

def after_step(context, step):
    step_name = re.sub(r"[^A-Za-z0-9_.-]", "_", step.name)
    allure.attach(context.driver.get_screenshot_as_png(), name=f"{step_name}_after_step", attachment_type=AttachmentType.PNG)  # Attach screenshot to Allure report
    #context.driver.save_screenshot(os.path.join(context.results_dir, f"{step.name}_after.png"))  # Save a screenshot after each step
    #allure.attach(context.driver.get_screenshot_as_png(), name=f"{step.name}_after_step", attachment_type=AttachmentType.PNG)  # Attach screenshot to Allure report
    print(f"Finished step: {step.name}")
