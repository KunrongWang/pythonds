import random

def random_number_list():
    list_of_numbers = []
    for _ in range(10):
        list_of_numbers.append(random.randint(1, 100))
    return list_of_numbers

def findKthSmallestNumber(list_of_numbers, k):
    sorted_list = sorted(list_of_numbers)
    for i in range(len(sorted_list)):
        if i == k - 1:
            return sorted_list[i]

if __name__ == "__main__":
    numbers = random_number_list()
    print("Random List of Numbers:", numbers)
    k = 3  # Example: Find the 3rd smallest number
    kth_smallest = findKthSmallestNumber(numbers, k)
    print(f"The {k}rd smallest number is: {kth_smallest}")
    