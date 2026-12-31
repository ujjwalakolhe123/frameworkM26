
#testcase1:-
# open browser
# enter url
# enter valid credentials:-
# username ----> standard_user
# password ---> secret_sauce
# click on login button
# expected result ----> inventory page should display
# close the browser


# from foldername.filename import function/class

from pages.LoginPage import Login
from time import sleep
import pytest

from utilities.login_read_excel import read_second_row  #used to read excel file data
user,passw = read_second_row()  #excel value stored in function read_second_row()are unpacked from tuple and saved in variables

@pytest.mark.skip  #you can skip test case if you dont want to run
def testcase1(sample):  #fixture passed here which return driver
    ob = Login(sample)   #fixture passed here which return driver
    ob.enter_username(user)  #excel variable value passed here for user
    ob.enter_password(passw)
    ob.click_login()
    sleep(4)
    assert sample.current_url=='https://www.saucedemo.com/inventory.html',sample.save_screenshot("screenshots/testcase_1.png")

# testcase2:-
# open browser
# enter url
# enter valid credentials:-
# username ----> standard_user
# password ---> wrong password
# click on login button
# expected result ----> validation /error msg should display on login page for wrong password
# close the browser

from utilities.login_read_excel import read_third_row  # import * can used
un2,pwd2 = read_third_row()

def testcase2(sample):
     ob = Login(sample)
     ob.enter_username(un2)
     ob.enter_password(pwd2)
     ob.click_login()
     sleep(20)   #add manually wrong password to login page and click on login screenshot get saved in folder for a bug
     assert sample.current_url=='https://www.saucedemo.com/',sample.save_screenshot("screenshots/testcase_2.png")


#testcase3:-
# open browser
# enter url
# enter invalid credentials:-
# username ----> 3$%^&*(  wrong username
# password ---> @#$%^&*  wrong password
# click on login button
# expected result ----> same page should display
# close browser

from utilities.login_read_excel import read_fourth_row  # import * can used
un3,pwd3 = read_fourth_row()

def testcase3(sample):
     ob = Login(sample)
     ob.enter_username(un3)
     ob.enter_password(pwd3)
     ob.click_login()
     sleep(20)   #add manually wrong password to login page and click on login screenshot get saved in folder for a bug
     assert sample.current_url=='https://www.saucedemo.com/',sample.save_screenshot("screenshots/testcase_2.png")
