def remove_duplicates_and_sort(numbers):
    unique_list = list(set(numbers))
    unique_list.sort()
    return unique_list
nums = input("Enter numbers separated by space:")
numbers = list(map(int, nums.split()))
result = remove_duplicates_and_sort(numbers)
print("Original list:",numbers)
print("List after removing duplicates and sorting:",result)