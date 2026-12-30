from xlrd import *

wb = open_workbook("test_data/login_excel.xlsx")
sheet = wb.sheet_by_name("Sheet1")

def read_second_row():
    row = sheet.row_values(1)  #row=[1,'standard_user','secret_sauce']
    un = row[1]  #stores standard_user value in un variable
    pwd = row[2]
    return un,pwd

def read_third_row():
    row = sheet.row_values(2)  #row=[1,'standard_user','wrong_password']
    un2 = row[1]
    pwd2 = row[2]
    return un2,pwd2
