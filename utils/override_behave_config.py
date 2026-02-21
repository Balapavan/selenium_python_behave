
#Override behave.ini configuration settings in environment.py to set up Allure reporting and Selenium WebDriver for test execution. This allows dynamic configuration of test results output and browser setup without modifying the behave.ini file directly. The code also includes hooks for attaching screenshots to Allure reports after each step and scenario, as well as setting dynamic titles and descriptions for scenarios.
import configparser
import os
import re

def override_behave_config(output_path):
    config = configparser.ConfigParser()
    ini_path = 'behave.ini'
    # read existing ini if present
    if os.path.exists(ini_path):
        config.read(ini_path)

    # Ensure behave section exists
    if not config.has_section('behave'):
        config.add_section('behave')

    # Override or add configuration settings
    config.set('behave', 'format', 'allure_behave.formatter:AllureFormatter')
    config.set('behave', 'outfiles', output_path)
    config.set('behave', 'stdout_capture', 'True')

    # Save the overridden configuration back to behave.ini
    with open(ini_path, 'w', encoding='utf-8') as configfile:
        config.write(configfile)
    

if __name__ == "__main__":
    output_path = os.path.join("automation_results", "206-02-08", "allure-results")
    override_behave_config(output_path)