# Search Algorithms

This repository contains two fundamental search algorithms: **Linear Search** and **Binary Search**.

***

## What are Search Algorithms?

Search algorithms are a set of instructions for finding a specific element within a data structure, such as an array or a list. The efficiency of a search algorithm is measured by how quickly it can find the target element, which is often expressed in terms of **time complexity**.

***

## Files in this Repo

### `linear_search.py`
This file contains the **Linear Search** algorithm.

**How it works:**
* Linear search, also known as **sequential search**, checks each element in a list one by one until it finds the target element.
* It's a straightforward but generally less efficient algorithm for large datasets.
* **Time Complexity:**
    * **Best Case:** $O(1)$ - The target element is the first item in the list.
    * **Worst Case:** $O(n)$ - The target element is the last item, or not in the list at all.

### `binary_search.py`
This file contains the **Binary Search** algorithm.

**How it works:**
* Binary search is a much more efficient algorithm, but it **requires the list to be sorted** beforehand.
* It works by repeatedly dividing the search interval in half. It compares the middle element of the list to the target value.
* If the middle element is the target, the search is complete.
* If the target is smaller, the search continues in the lower half of the list.
* If the target is larger, the search continues in the upper half. 
* This process continues until the target element is found or the interval is empty.
* **Time Complexity:**
    * **Best Case:** $O(1)$ - The target element is the middle item.
    * **Worst Case:** $O(log n)$ - The search space is halved with each step.

***

## Which one should I use? 🤔

| Algorithm | **When to use it** |
| :--- | :--- |
| **Linear Search** | When the list is **unsorted** or very small. |
| **Binary Search** | When the list is **sorted** and large. |

**In summary, for sorted data, Binary Search is almost always the better choice due to its superior efficiency.**
