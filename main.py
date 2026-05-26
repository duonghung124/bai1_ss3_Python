# bien dung de tich luy phai dc dat trong vong lap for

print('---- phan mem tinh tong luong')
total_budget = 0
for employee_number in range(1,4):
    salary = int(input('nhap muc luong: '))
    total_budget = total_budget + salary
print('ket qua:',total_budget)