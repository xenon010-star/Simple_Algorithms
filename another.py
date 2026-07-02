# string = input()
# result = len(string)
# print(result)

# string = input()
# result = 0
# for i in string:
#  result += 1
# print(result)

# num = int(input())
# for i in range(0,num,1):
#     if i!= 0:
#         print(i)

n = int(input())
nums = list(map(float, input().split("|")))
play = nums.sort()
for i in nums:
    if i != nums[-1]:
        if i== int(i):
            print(int(i), end=" ")
        else:
            print(i, end=" ")
    else:
        if i== int(i):
            print(int(i))
        else:
            print(i)

# question = input()
# word = question.split()
# new = word[-1].rstrip('?')
# last_name= new + "."
# print(last_name)


