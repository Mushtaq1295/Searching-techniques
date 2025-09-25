def binSearch(a, x):
    l = sorted(a)  # Ensure the array is sorted
    print(l)
    if len(l) == 0:  # Edge case: Empty list
        return -1
    elif len(l) == 1:  # Edge case: Single element list
        return 0 if l[0] == x else -1
    else:
        start = 0
        end = len(l) - 1
        while start <= end:  # Fix: Use a loop to perform binary search
            mid = (start + end) // 2
            if l[mid] > x:  # Fix: Compare l[mid] instead of mid
                end = mid - 1
            elif l[mid] < x:  # Fix: Compare l[mid] instead of mid
                start = mid + 1
            else:
                return mid  # Found the element
        return -1  # Element not found

print(binSearch([99, 8, 34, 12, 67, 45, 4], 4))  # Output: 0
