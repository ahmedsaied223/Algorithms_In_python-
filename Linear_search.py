def search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
        else:
            continue




arr = [1,2,3,4,5,6,7,8,9]
target = 9

print(search(arr, target))

