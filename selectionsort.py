def selection_sort(nums):
    n=len(nums)
    for i in range(n):
        mid=i
        for j in range(i+1,n):
            if nums[j]<nums[i]:
                mid=j
        nums[i],nums[mid]=nums[mid],nums[i]
    return nums
a=selection_sort([2,1,3,4,5,7,6,])
print(a)

