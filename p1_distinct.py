#P1: Distinct
#count how many different values are in the list

def solution(nums):
    unique_bag=set()
    i = 0
    while i<len(nums):
        unique_bag.add(nums[i]) #sets ignore duplicates
        i+=1
    count = len(unique_bag)
    return count
