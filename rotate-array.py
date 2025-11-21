#right rotation
def rotateArray(nums,k):
    n = len(nums)
    k = k % n
    temp = [0] * k
    for i in range(k):
        temp[i] = nums[n-k+i]
        
    for i in range(n - 1, k - 1, -1):
        nums[i] = nums[i-k]
    
    for i in range(k):
        nums[i] = temp[i]   
    return nums
        
nums = [1,2,3,4,5,6,7] 
k = 3      
# print(rotateArray(nums,k))


def countPrimes(n):
    if n == 0 or n==1:
        return 0
        
    count = 0   
    primeCount = 0 
    for i in range(2,n+1):
        count = 0
        for j in range(1,i+1):
            if i % j == 0:
                count +=1
        if count == 2:
            primeCount +=1
    return primeCount  

print(countPrimes(10))   
                        