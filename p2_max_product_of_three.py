#P2: MaxProductOfThree
#find the biggest product of any three numbers

def solution(nums):
    sorted_nums = sorted(nums) #smallest to biggest
    n=len(sorted_nums)

    top_three = sorted_nums[n-1]*sorted_nums[n-2] * sorted_nums[n-3] #three biggest
    two_negs_one_big=sorted_nums[0] * sorted_nums[1]*sorted_nums[n-1] #two negatives make a positive

    if top_three > two_negs_one_big:
        return top_three
    else:
        return two_negs_one_big
