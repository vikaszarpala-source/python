arr = [10, 50, 20, 80, 30]

largest = arr[0]

for i in arr:
    if i > largest:
        largest = i

print("Largest:", largest)