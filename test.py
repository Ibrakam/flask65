# from typing import List
#
# nums = [3, 2, 3]
# target = 6
#
#
# def twoSum(nums: List[int], target: int) -> List[int]:
#     print(enumerate(nums))
#     for i, j in enumerate(nums):
#         if nums[i] + nums[j] == target and i != j:
#             print([i, j])
#
#
# twoSum(nums, target)
lists_1 = [[1, 4, 5], [1, 3, 4], [2, 6]]


def mergeklist(lists):
    values = []
    for i in lists:
        print(i)
        for j in i:
            values.append(j)

    values.sort()

    return values


print(mergeklist(lists_1))
