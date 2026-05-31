# Assignment-Mastering-useEffect-with-a-Responsive-Canvas
# Selection Sort Assignment

## Overview

This project demonstrates the Selection Sort algorithm in Python. The program sorts a list of integers in ascending order and includes several test cases to verify that the algorithm works correctly.

## Files

* `selection_sort.py` - Contains the Selection Sort implementation and test cases.
* `README.md` - Contains the project description and analysis.

## How to Run

1. Download the project files.
2. Open a terminal in the project folder.
3. Run:

```bash
python selection_sort.py
```

## Test Cases

The following test cases were used:

1. Random array of integers
2. Already sorted array
3. Descending order array
4. Array with all identical values
5. Empty array
6. Single-element array

## Results

All test cases were successfully sorted into ascending order.

## Time Complexity

Selection Sort has a time complexity of **O(n²)**.

The algorithm uses two loops. The outer loop moves through each position in the list, while the inner loop searches for the smallest remaining element. Because every element is compared multiple times, the running time grows quadratically as the input size increases.

## Space Complexity

Selection Sort has a space complexity of **O(1)**.

The algorithm sorts the data directly within the original list and only uses a small amount of extra memory for variables.

## Stability

Selection Sort is generally considered **not stable** because swapping elements can change the relative order of equal values.

## Conclusion

Selection Sort is easy to understand and implement. It is useful for learning sorting concepts, but it is not efficient for large datasets because of its O(n²) time complexity.
