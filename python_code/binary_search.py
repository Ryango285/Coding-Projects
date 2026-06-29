needle = 3
haystack = [1, 3, 5, 6, 7]

l, r = 0, len(haystack) - 1

while l < r:
    mid = l + (r-l) // 2
    if haystack[mid] == needle:
        print(f"found at {mid+1}")
        break
    elif haystack[mid] < needle:
        l = mid + 1
        print("needle bigger")
    elif haystack[mid] > needle:
        r = mid - 1
        print("needle smaller")
    else:
        print("not found")
        break
    