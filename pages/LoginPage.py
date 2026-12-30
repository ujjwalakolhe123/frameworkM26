class Login:
    un = "id","user-name"  #tuple value stored here in variable un .tuple packing done
    pwd = "id","password"
    login = "id","login-button"

    def __init__(self,driver):
        self.driver = driver

    def enter_username(self,u):
        self.driver.find_element(*Login.un).send_keys(u)  #any variablename you can pass here u or un or user any.it is only placeholder for value

    # tuple unpacking done here by * symbol

    def enter_password(self, p):
        self.driver.find_element(*Login.pwd).send_keys(p)

    def click_login(self):
        self.driver.find_element(*Login.login).click()