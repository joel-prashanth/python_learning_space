# In: [1,2,3,4]
# Out: [1,3,6,10]


def running_sum(nums):

    print(nums)

    total = 0
    result = []

    for num in nums:
        total += num
        result.append(total)

    return result


print(running_sum([1, 2, 3, 4]))
