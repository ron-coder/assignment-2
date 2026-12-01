#P3: Triangle
#return 1 if any three numbers can make a triangle, otherwise 0

def solution(nums):
    sorted_nums=sorted(nums)
    found = 0
    for spot in range(len(sorted_nums) - 2):
        a = sorted_nums[spot]
        b=sorted_nums[spot+1]
        c = sorted_nums[spot + 2] #c is the biggest of the three
        if a+b > c: #only check needed after sorting
            found = 1
            break
    return found
