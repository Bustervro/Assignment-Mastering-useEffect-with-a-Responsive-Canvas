import random

def selection_sort(arr):
    # Go through each position in the list
    for i in range(len(arr)):
        min_index = i

        # Find the smallest number in the remaining unsorted part
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j

        # Swap the smallest number with the current position
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


def selection_sort_descending(arr):
    # Same idea, but find the largest number instead
    for i in range(len(arr)):
        max_index = i

        for j in range(i + 1, len(arr)):
            if arr[j] > arr[max_index]:
                max_index = j

        arr[i], arr[max_index] = arr[max_index], arr[i]

    return arr


# Test cases
test_cases = {
    "Random array": [random.randint(1, 100) for _ in range(10)],
    "Already sorted": [1, 2, 3, 4, 5],
    "Descending array": [9, 7, 5, 3, 1],
    "All same elements": [4, 4, 4, 4],
    "Empty array": [],
    "One element": [10]
}

print("Selection Sort Test Results:\n")

for name, arr in test_cases.items():
    original = arr.copy()
    sorted_arr = selection_sort(arr.copy())
    print(f"{name}:")
    print(f"Original: {original}")
    print(f"Sorted:   {sorted_arr}")
    print()

print("Descending Sort Example:")
example = [5, 2, 9, 1, 6]
print("Original:", example)
print("Descending:", selection_sort_descending(example.copy()))
