# Use same logic as we did in Allocate Minimum Pages problem
def painter(a, m):
    n = len(a)
    if(m > n): return max(a)

    l = max(a)
    r = sum(a)
    ans = -1

    while(l <= r):
        mid = l+ (r-l)//2
        
        if valid(a, m, mid):
            ans = mid
            r = mid - 1
        else:
            l = mid + 1
    return ans
def valid(a, m, mid):
    painterCount = 1
    currSum = 0

    for num in a:
        if currSum + num  > mid:
            painterCount += 1
            currSum = num

            if painterCount > m:
                return False
        else:
            currSum += num

    return True

print(painter([40,30,10,20], 2))  # Expected output: 60