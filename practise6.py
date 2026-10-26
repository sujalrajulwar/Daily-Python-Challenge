arr = [10, 1, 2, 8, 4, 5]
x = 9

lst = []
for i in range(len(arr)):
    if arr[i] <= x:
        lst.append(arr[i])
    else:
        continue
print(len(lst))
