def razn(number1, number2):
    return number1 - number2

numbers_1 = [10, 20, 30]
numbers_2 = [4, 5, 6]
result = map(razn, numbers_1, numbers_2)
print (list(result))
