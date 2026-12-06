def binary_recur (arry, start, end, target):
    if end >= start:

        mid = start + end -1 //2

        if arry[mid] < target:
            binary_recur(arry, mid+1, end, target)

        elif arry[mid] > target:
            return binary_recur(arry, start, mid-1, target)
        else:
            return mid

    else:
        return -1


arr = [1,2,3,4,5,6,7,8,9,10]
target = 9

result = binary_recur(arr, 0, len(arr)-1, target)

if result != -1:
    print("element is a present at index", str(result))
else:
    print("element is not present at index", str(result))

