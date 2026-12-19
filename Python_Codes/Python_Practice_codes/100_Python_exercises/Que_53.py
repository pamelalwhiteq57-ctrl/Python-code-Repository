# Question:53
'''
给定一个列表nums和目标值target，把target元素移动到列表最前面，其他元素相对顺序不变
'''
def move_target_front(nums, target):
    temp_list = [target]
    for i in nums:
        temp_list.append(i)
    return temp_list
if __name__ == "__main__":
    nums = [1, 3, 2, 4, 5]
    target = 2
    result = move_target_front(nums, target)
    print("原列表:", nums)
    print("目标值:", target)
    print("结果列表:", result)
    