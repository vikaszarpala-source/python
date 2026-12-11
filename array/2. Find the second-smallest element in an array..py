arr = [10, 20, 40, 30, 50]

smallest = arr[0]
second = arr[0]

for i in arr:
    if i < smallest:
        second = smallest
        smallest = i
    elif i < second and i != smallest:
        second = i

print("Second Smallest:", second)