n = [10, 20, 30, 40, 50]
reversed_list = []
for i in range(len(n)-1, -1, -1):
    reversed_list.append(n[i])
print("Original list:", n)
print("Reversed list:", reversed_list)