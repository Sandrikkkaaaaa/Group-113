"""
5) ახსენით რა არის slicing
"""

# Slicing copies a piece of a string or list from start up to (not including) stop using [start:stop], leaving the original untouched

word = "hello"
nums = [10, 20, 30, 40]

print(word[1:4])  # ell
print(nums[0:2])  # [10, 20]
print(word)       # hello (unchanged)
print(nums)       # [10, 20, 30, 40] (unchanged)