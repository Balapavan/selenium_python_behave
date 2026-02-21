@allure.label.owner:Pavan
Feature: open behave home page
    Background: Common steps for all scenarios
        Given open the browser
        When I navigate to "https://behave.readthedocs.io/en/latest/"
  @allure_severity(allure.severity_level.MAJOR)
  Scenario: open behave home page
    Then I should see the title "behave 1.4.0.dev0 documentation"
  @smoke
  Scenario Outline: Verify Search Results
    Then Enter this value in search "<title>"
    Examples:
      | title            |
      | before_all       |
      | after_All        |
  @allure_severity(allure.severity_level.CRITICAL)
  @smoke, @critical
  Scenario:Click on Install button
    When I click on Install button
    Then I should see install page title "Installation - behave 1.4.0.dev0 documentation"