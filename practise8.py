arr = [12, 35, 1, 10, 34, 1]
# find second largest

largest = arr[0]
# second_largest = 0
second_largest = largestD
for i in range(len(arr)):
    current = arr[i]

    if current > largest:
        second_largest = largest
        largest = current

    elif current > second_largest and current < largest:
        second_largest = current
