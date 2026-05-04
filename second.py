# [1,2,3]

# Given a list of numbers your task is to create a pair of 3 numbers with all possible outcomes

# Examples
# (1, 2, 3)
# (1, 3, 2)
# (2, 1, 3)
# (2, 3, 1)


# (1) solw using static

# no1 = input("Enter your no 1: ")
# no2 = input("Enter your no 2: ")
# no3 = input("Enter your no 3: ")

# l1 =[]
# l1.append(no1,no2,no3)
# print(l1)


# print(no1,no2,no3)
# print(no1,no3,no2)
# print(no2,no1,no3)
# print(no2,no3,no1)
# print(no3,no1,no2)
# print(no3,no2,no1)


# (2) solw using purmutation

# from itertools import permutations


# nums = [1, 2, 3]


# all_permutations = list(permutations(nums))


# print("All possible:")
# for p in all_permutations:
#     print(p)


# (3) sollw this program using recursion

# def permute(arr):
#     if len(arr) == 0:
#         return [[]]
    
#     result = []
#     for i in range(len(arr)):
#         rest = arr[:i] + arr[i+1:]
#         for p in permute(rest):
#             result.append([arr[i]] + p)
    
#     return result

# print(permute([1,2,3]))

count = 0
def combination(lst, idx):
    
    global count 
    if len(lst) == idx:
         print(lst)
         count += 1 
        
    
    for i in range(idx, len(lst)):
        lst[i], lst[idx] = lst[idx], lst[i]

        combination(lst, idx+1)
        
        lst[i], lst[idx] = lst[idx], lst[i]
    
  

combination([1, 2, 3,4], 0)
print(f"the total result : {count}")
