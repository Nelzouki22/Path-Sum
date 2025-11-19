# 🌳 LeetCode 112 – Path Sum (Python Solution)

## 📝 Description
This repository contains a clean and well-documented solution to the **LeetCode Problem 112: Path Sum** using the Python programming language.

The task is to determine whether a binary tree has a **root-to-leaf** path such that the **sum of all node values along the path equals `targetSum`**.

A **leaf node** is a node with **no children**.

---

## 📌 Problem Statement

Given the `root` of a binary tree and an integer `targetSum`, return:

- `True` → if *any* root-to-leaf path has a sum equal to `targetSum`.
- `False` → otherwise.

---

## 🖥️ Example

### **Example 1**

Input:
root = [5,4,8,11,null,13,4,7,2,null,null,null,1]
targetSum = 22

Output:


Explanation:  
A valid path is `5 → 4 → 11 → 2` where the sum is 22.

---

### **Example 2**

Input:
root = [1,2,3]
targetSum = 5

There are two root-to-leaf paths:  
`1 → 2` (sum = 3)  
`1 → 3` (sum = 4)

None equals 5.

---

## 🚀 Solution Approach

We solve this problem using **recursion** (depth-first search).  
The idea is:

1. Subtract the current node value from `targetSum`.
2. If the node is a **leaf**, check whether the remaining sum is `0`.
3. Otherwise, recursively check the left and/or right subtrees.
4. If any path returns `True`, the final result is `True`.

---

## 🧠 Time & Space Complexity

| Operation | Complexity |
|----------|------------|
| Time     | **O(n)** — We may visit every node |
| Space    | **O(h)** — The height of the tree (recursion stack) |

---

## 🧩 Python Code

```python
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def hasPathSum(self, root, targetSum):
        # If the tree is empty
        if not root:
            return False
        
        # Subtract current node value from the targetSum
        targetSum -= root.val
        
        # If this is a leaf node
        if not root.left and not root.right:
            return targetSum == 0
        
        # Recursively check left and right children
        return (self.hasPathSum(root.left, targetSum) or
                self.hasPathSum(root.right, targetSum))
🧪 How to Run

Install Python 3.8+

Save the script as path_sum.py

Run in terminal:
python path_sum.py
⭐ Future Enhancements

Add iterative (stack-based) solution

Add visualization of the tree

Add unit tests for multiple tree inputs

🙌 Author

Created by Nadir Elozuki 
Feel free to contribute or open issues!
📬 Contact

If you have any questions or want help with more LeetCode problems:
Open an issue or send a message!  https://leetcode.com/u/Nadir_Elzouki
