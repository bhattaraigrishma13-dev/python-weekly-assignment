def count_occurrences(numbers):
    freq = {}
    for num in numbers :
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1
    return freq
list1 = [1,2,3,3,1,4]
list2 = [6,6,6,6]
list3 = [7,8,9,5,6,4]
print("List 1:", list1)
print("Frequency:", count_occurrences(list1))
print("\nList 2:", list2)
print("Frequency:", count_occurrences(list2))
print("\nList 3:", list3)
print("Frequency:", count_occurrences(list3))
    