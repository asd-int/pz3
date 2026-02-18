stroka = ["apple", "banana", "cherry", "date", "elderberry"]
result = filter(lambda x: x.endswith("y"), stroka)
print(list(result))