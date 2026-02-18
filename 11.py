numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
kratn = list(map(lambda x: x+5, filter(lambda x: x % 2 == 0, numbers)))
result = (kratn.pop(0) if n % 2 == 0 else n for n in numbers)
print(list(result))