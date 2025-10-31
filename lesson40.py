# matrix = [[2,4,6], [8, 10], [12, 14, 16]]
# print(matrix[2][1])  # Output: 14

# nested_list = input("Enter a nested list (e.g., [[1,2],[3,4]]): ")
# for i in range(len(nested_list)):
#     for j in range(len(nested_list[i])):
#         print(nested_list[i][j])
# print("Length of nested list:", len(nested_list))




# nested_list=[]
# for i in range(3):
#     nested_list.append([])
#     for j in range(5):
#         a=int(input('введiть елемент: '))
#         nested_list[i].append(a)
# sums=[sum(sublist) for sublist in nested_list]
# print(sums)




# nested_list=[]
# for i in range(3):
#     nested_list.append([])
#     for j in range(5):
#         a=int(input('введiть елемент: '))
#         nested_list[i].append(a)
# minimal = [min(sublist) for sublist in nested_list]
# print(minimal)









# a = [5.4, 6.7, 10.4]
# nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
# a.append(nums)
# print(a)





matrix = [list(map(int, input().split())) for _ in range(3)]
last = [row[-1] for row in matrix]
print(last)