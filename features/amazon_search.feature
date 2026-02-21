@smoke
Feature:  Verify Amazon Search
    Background:
        Given Open Amazon page "https://www.amazon.in/"
    Scenario Outline: verify search 
        When Enter "<Product>" product in search
        Then identify the list of products
    
    Examples:
        | Product   |
        | Mobile    |
        | Laptop    |


