FIRST_BAD = 4  # the tests change this

def is_bad_version(v):
    return v >= FIRST_BAD

def first_bad_version(n):
    left = 1
    right = n

    while left < right:
        mid = left + (right - left) // 2
        if is_bad_version(mid):
            right = mid
        else:
            left = mid + 1

    return left

print(first_bad_version(5))
