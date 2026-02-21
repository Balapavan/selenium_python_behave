#Install following lib for automation work
pip install selenium
pip install behave
pip install allure-behave
pip install pandas
pip install openpyxl
pip install behavex

#Detailed Document to Learn
https://www.tutorialspoint.com/behave/index.htm


#To Setup Allure reports it required Java
#we need to setup allure home path system variables 
#we need to install scope from power shell before installing Allure

#how to run scripts
python -m behave

#Parallel execution
behavex -t=@smoke --parallel-processes=3 --parallel-scheme=scenario
behavex --parallel-processes=4 --parallel-scheme=scenario

#Retry Failed test cases
behave f rerun o failed_features.feature
behave @failed_features.feature

#to view reports
allure server ./reportspath
example 
allure serve reports/allure-results/2026-02-08/allure-reports