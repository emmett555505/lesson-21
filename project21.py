n = int(input("enter the number you would like to be counted : "))

test_dict = {'dodingal':3, 'is':2, 'best':2, 'for':2, 'coding':1}

print("the original ditctionary : " + str(test_dict))

res = 0
for key in test_dict:
    if test_dict[key] == n:
        res = res + 1
        
print("frequency of your chosen number is : " + str(res))