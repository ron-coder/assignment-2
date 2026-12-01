#P5: MinAbsSumOfTwo
#find the pair whose sum is closest to zero, a number can pair with itself

def solution(nums):
    sorted_nums = sorted(nums)
    low_end=0
    high_end = len(sorted_nums)-1
    closest_to_zero = float('inf')

    while low_end <= high_end: #<= so a number can pair with itself
        p = sorted_nums[low_end]+sorted_nums[high_end]
        if abs(p) < closest_to_zero:
            closest_to_zero=abs(p)
        if p<0:
            low_end = low_end + 1 #need a bigger number
        else:
            high_end -= 1 #need a smaller number
    return closest_to_zero
