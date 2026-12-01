#P4: AbsDistinct
#count different values once minus signs are ignored

def solution(nums):
    size_bag = set()
    for num in nums:
        if num<0:
            size_bag.add(-num) #-3 becomes 3
        else:
            size_bag.add(num)
    return len(size_bag)
