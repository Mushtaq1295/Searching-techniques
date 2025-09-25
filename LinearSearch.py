def linSearch(a, x):
    for i in range(len(a)):
        if a[i] == x:
            return i
    return -1
print(linSearch([99, 8, 34, 12, 67, 45, 4], 4))  # Output: 0
