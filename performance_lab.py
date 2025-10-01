# 🔍 Problem 1: Find Most Frequent Element
# Given a list of integers, return the value that appears most frequently.
# If there's a tie, return any of the most frequent.
#
# Example:
# Input: [1, 3, 2, 3, 4, 1, 3]
# Output: 3

def most_frequent(numbers):
    frequency = {}
    for num in numbers:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1
    most_frequent_num = max(frequency, key=frequency.get)

    return most_frequent_num
input_str = input("Please enter a list of integers: ")
numbers = list(map(int, input_str.split(',')))

print("Most frequent integer is:", most_frequent(numbers))


"""
Time and Space Analysis for problem 1:
- Best-case: o(n) would be the best case in the event that all inputs are already sorted and only one unique element in the input. 
- Worst-case: o(n) is also the worst case as it has to go theough the list at least once to count the frequency of integers. 
- Average-case: o(n) again as it still must go through the input list at least once to count the frequency.
- Space complexity: The space complexity is dependnt on the number of unique values put in by the user, in a case where each value is unique it will store n unique keys making the space complexity o(n).
- Why this approach? This approach is efficent as it does a single pass to build the frequency dictionary, this approach was also simple for me to make and understand. 
- Could it be optimized? The only optimization I could think of would be use a counter variable to help if the input list is extremely large, this could make it take longer to work but should use less space. 
"""


# 🔍 Problem 2: Remove Duplicates While Preserving Order
# Write a function that returns a list with duplicates removed but preserves order.
#
# Example:
# Input: [4, 5, 4, 6, 5, 7]
# Output: [4, 5, 6, 7]

def remove_duplicates(nums):
    seen = set()
    result = []
    for num in nums:
        if num not in seen:
            result.append(num)
            seen.add(num)
    return result
input_list = input("Please enter a list of integers: ")

input_list = [int(x.strip()) for x in input_list.split(",")]

output_list = remove_duplicates(input_list)

print("List with no duplicates: ", output_list)

"""
Time and Space Analysis for problem 2:
- Best-case: The best case is when there are no duplicates, making the time complexity o(n) n would be the number of integers in the list. 
- Worst-case: the worst case would be o(n) again but it occurs when all the elemts are duplicates making it have to check each one off itself. 
- Average-case: The average case is when there are a few duplicates, like the best case this would be o(n)
- Space complexity: would be o(n) because it will have to store all the unique values
- Why this approach? This approach is effecient as it will remove duplicates after a single pass through, it will also maintain the order of the list. 
- Could it be optimized? I can not think of any way to further optimize my solution. 
"""


# 🔍 Problem 3: Return All Pairs That Sum to Target
# Write a function that returns all unique pairs of numbers in the list that sum to a target.
# Order of output does not matter. Assume input list has no duplicates.
#
# Example:
# Input: ([1, 2, 3, 4], target=5)
# Output: [(1, 4), (2, 3)]

def find_pairs(nums, target):
    seen = set()
    result = [] 
    for num in nums:
        complement = target - num
        if complement in seen:
            result.append((complement, num))
        seen.add(num)
    return result 
def get_user_input():
    nums = list(map(int, input("Please enter integers (space seprated): ").split(',')))
    target = int(input("enter the target sum: "))
    return nums, target
def main():
    nums, target = get_user_input()
    pairs = find_pairs(nums, target)

    print("These pairs sum to", target, ":", pairs) 

if __name__ == "__main__":
    main()
    
    

"""
Time and Space Analysis for problem 3:
- Best-case: The best case is when no pairs sum to the target, It would be o(n) with n representing the length of the nums list.
- Worst-case: The worst case is when almost every number will pair to make the target sum, 
- Average-case: The average case si simply when there are a few pairs that will sum to the target value, this once again would be o(n)
- Space complexity: o(n) as the seen set stores up to n different numbers depending on the size of the input. 
- Why this approach? I went with this approach to make it efficent and also to avoid any nested loops. 
- Could it be optimized? the only optimization I could think of would be to make changes to help it work faster with larger sets of numbers submitted within the input. 
"""


# 🔍 Problem 4: Simulate List Resizing (Amortized Cost)
# Create a function that adds n elements to a list that has a fixed initial capacity.
# When the list reaches capacity, simulate doubling its size by creating a new list
# and copying all values over (simulate this with print statements).
#
# Example:
# add_n_items(6) → should print when resizing happens.

def add_n_items(n):
    capacity = 3
    list = [None] * capacity
    size = 0 

    for i in range(n):
        if size == capacity:
            print(f"Resizing the capacity from {capacity} to {capacity * 2}")
            new_list = [None] * (capacity * 2)
            for j in range(size):
                new_list[j] = list[j]
            list = new_list
            capacity *= 2
        list[size] = i
        size += 1
        print(f"added {i}, current size is: {size}, current capacity is: {capacity}")
    

"""
Time and Space Analysis for problem 4:
- When do resizes happen? A resize would occur when the list size reaches the current capacity.
- What is the worst-case for a single append? The worst case for one append would be o(n) and it would occur with a resize. 
- What is the amortized time per append overall? I believe that the amortized time per append would be o(1) as the cost of appending would remain constant. 
- Space complexity: the space complexity would be o(n) as the list will continously grow to fit n number of elements.
- Why does doubling reduce the cost overall? doubling would reduce the cost overall by distributing the diffrent costs of resizes across many differnt appends making the cost more constant.
"""


# 🔍 Problem 5: Compute Running Totals
# Write a function that takes a list of numbers and returns a new list
# where each element is the sum of all elements up to that index.
#
# Example:
# Input: [1, 2, 3, 4]
# Output: [1, 3, 6, 10]
# Because: [1, 1+2, 1+2+3, 1+2+3+4]

def running_total(nums):
    total = 0 
    result = []
    for num in nums:
        total += num
        result.append(total)
    return result

input_list = list(map(int, input("Please enter a list of integers: ").split(',')))
print(running_total(input_list))
    
    
"""
Time and Space Analysis for problem 5:
- Best-case: The best case would be o(n) as it has to go through all elements once no matter what. 
- Worst-case: The worst case would still be o(n) as said before it must go through all elements once. 
- Average-case: And once again o(n) for the same reason stated above. 
- Space complexity: o(n) as the function will create a new list that is the same length as the input list. 
- Why this approach? I went with this approach becuase it was simple for me to make and understand while also avoiding a headache with more complex data structures. 
- Could it be optimized? The only thing I can think of would be to modify the input list instead of creating a new list each time. 
"""
""" Opmized version of problem 5 
def running_total(nums):
    for i in range(1, len(nums)):
        nums[i] += nums[i - 1]
    return nums

input_list = list(map(int, input("Please enter a list of integers (comma-separated): ").split(',')))
print(running_total(input_list)) 
this version has its time cimplexity remain 0(n) but its space complexity instead is o(1)."""

    