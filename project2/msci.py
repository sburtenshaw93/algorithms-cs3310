"""
    Merge-Sort: Counting Inversions
    Project 2
    Group Members: Sarah Burtenshaw
"""

from __future__ import annotations
from typing import List, Iterable
import pathlib
import re
import sys

# --- Reading numbers from files ------------------------------------------------
_NUMBER_RE = re.compile(r"-?\d+")

def read_integers(path: str | pathlib.Path) -> List[int]:
    """
    Read integers from a text file and return them as a list.
    Works for: one number per line OR numbers separated by spaces/commas.
    """
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")
    return [int(m.group()) for m in _NUMBER_RE.finditer(text)]

"""
MERGE SORT INVERSION COUNTING - SLOW METHOD (O(n^2))

What is an INVERSION?
An inversion is a pair of numbers where the BIGGER number comes BEFORE the smaller number.
In other words: if i < j but arr[i] > arr[j], that's an inversion!

-------------------------------------------------------------------------------------------
EXAMPLE ARRAY: [2, 3, 8, 6, 1]

 |-------------------|
 | 2 | 3 | 8 | 6 | 1 | Original Array
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|

We'll check EVERY PAIR where i < j and see if arr[i] > arr[j]

-------------------------------------------------------------------------------------------
STEP 1: Start with i = 0 (value = 2)
Compare 2 with everything after it:

 |-------------------|
 | 2 | 3 | 8 | 6 | 1 |
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
   ^   ^
   i   j

i = 0
j = 1
arr[0]=2, arr[1]=3
Is 2 > 3? NO -> Not an inversion
Inversions so far: 0

-----------------------------------------------------------
 |-------------------|
 | 2 | 3 | 8 | 6 | 1 |
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
   ^       ^
   i       j

i = 0
j = 2
arr[0]=2, arr[2]=8
Is 2 > 8? NO -> Not an inversion
Inversions so far: 0

-----------------------------------------------------------
 |-------------------|
 | 2 | 3 | 8 | 6 | 1 |
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
   ^           ^
   i           j

i = 0
j = 3
arr[0]=2, arr[3]=6
Is 2 > 6? NO -> Not an inversion
Inversions so far: 0

-----------------------------------------------------------
 |-------------------|
 | 2 | 3 | 8 | 6 | 1 |
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
   ^               ^
   i               j

i = 0
j = 4
arr[0]=2, arr[4]=1
Is 2 > 1? YES! -> INVERSION FOUND!
Inversions so far: 1

-------------------------------------------------------------------------------------------
STEP 2: Move to i=1 (value = 3)
Compare 3 with everything after it:

 |-------------------|
 | 2 | 3 | 8 | 6 | 1 |
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
       ^   ^
       i   j

i = 1
j = 2
arr[1]=3, arr[2]=8
Is 3 > 8? NO -> Not an inversion
Inversions so far: 1

-----------------------------------------------------------
 |-------------------|
 | 2 | 3 | 8 | 6 | 1 |
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
       ^       ^
       i       j

i = 1
j = 3
arr[1]=3, arr[2]=6
Is 3 > 6? NO -> Not an inversion
Inversions so far: 1

-----------------------------------------------------------
 |-------------------|
 | 2 | 3 | 8 | 6 | 1 |
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
       ^           ^
       i           j

i = 1
j = 4
arr[1]=3, arr[4]=1
Is 3 > 1? YES! -> INVERSION FOUND!
Inversions so far: 2

-------------------------------------------------------------------------------------------
STEP 3: Move to i=2 (value = 8)
Compare 8 with everything after it:

 |-------------------|
 | 2 | 3 | 8 | 6 | 1 |
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
           ^   ^
           i   j

i = 2
j = 3
arr[2]=8, arr[3]=6
Is 8 > 6? YES! -> INVERSION FOUND!
Inversions so far: 3

-----------------------------------------------------------
 |-------------------|
 | 2 | 3 | 8 | 6 | 1 |
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
           ^       ^
           i       j

i = 2 
j = 4
arr[2]=8, arr[4]=1
Is 8 > 1? YES! -> INVERSION FOUND!
Inversions so far: 4

-------------------------------------------------------------------------------------------
STEP 4: Move to i=3 (value = 6)
Compare 6 with everything after it:

 |-------------------|
 | 2 | 3 | 8 | 6 | 1 |
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
               ^   ^
               i   j

i = 3
j = 4
arr[3]=6, arr[4]=1
Is 6 > 1? YES! -> INVERSION FOUND!
Inversions so far: 5

-------------------------------------------------------------------------------------------
STEP 5: We're done!
i=4 is the last element, so no more pairs to check.

FINAL ANSWER: 5 inversions

-------------------------------------------------------------------------------------------
SUMMARY OF ALL INVERSIONS WE FOUND:
1. (2, 1) at indices (0, 4)
2. (3, 1) at indices (1, 4)
3. (8, 6) at indices (2, 3)
4. (8, 1) at indices (2, 4)
5. (6, 1) at indices (3, 4)

-------------------------------------------------------------------------------------------
WHY IS THIS SLOW?
For an array of size n:
- We check n-1 pairs for the first element
- Then n-2 pairs for the second element
- Then n-3 pairs for the third element
- And so on...

Total comparisons = (n-1) + (n-2) + (n-3) + ... + 1 = n(n-1)/2

For our 5-element array: 5 x 4/2 = 10 comparisons
For a 100,000-element array: 100,000 x 99,999/2 = 4,999,950,000 comparisons! 😱

Time Complexity: O(n^2)
Space Complexity: O(1)

That's why we use the fast method (merge sort) for big arrays!

-------------------------------------------------------------------------------------------
"""

# --- Easy but slow method -------------------------------------------------------
def count_inversions_slow(arr: List[int]) -> int:
    """
    Simple idea: check every pair (i, j) with i < j.
    If arr[i] > arr[j], that's one inversion.

    Time complexity: O(n^2)  (good for small n; too slow for huge files)
    """
    n = len(arr)
    inversion = 0
    for i in range(n): 
        for j in range(i + 1, n):
            if arr[i] > arr[j]: # Checking the value and seeing which is higher and lower
                inversion += 1 # inversions counter
    return inversion

"""
MERGE SORT INVERSION COUNTING - FAST METHOD (O(n log n))

KEY IDEA:
Instead of checking every pair (slow), we use MERGE SORT's divide-and-conquer approach.
While merging two sorted halves, we can count inversions EFFICIENTLY!

-------------------------------------------------------------------------------------------
EXAMPLE ARRAY: [2, 3, 8, 6, 1]

The algorithm has 3 steps:
1. DIVIDE the array into two halves
2. Recursively count inversions in EACH half
3. Count inversions BETWEEN the halves while MERGING

Let's visualize this step-by-step!

===========================================================================================
PHASE 1: DIVIDE THE ARRAY (Breaking it down)
===========================================================================================

Start with full array
 |-------------------|
 | 2 | 3 | 8 | 6 | 1 |  <- Full array
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 |  Index
 |-------------------|

Split in the middle (index 2):

  Two halves
 |-----------|           |-----------|
 | 2 | 3 | 8 |           |  6  |  1  |  <- Left half & Right half
 |-----------|           |-----------|
   lo=0  mid=2             mid=2  hi=5

Split each half again:

   Four pieces
 |-------|  |---|          |---|  |---|
 | 2 | 3 |  | 8 |          | 6 |  | 1 | <- Keep splitting
 |-------|  |---|          |---|  |---|

 Individual elements (BASE CASE - can't split further)
 |---|  |---|  |---|        |---|  |---|
 | 2 |  | 3 |  | 8 |        | 6 |  | 1 | <- Single elements have 0 inversions
 |---|  |---|  |---|        |---|  |---|
"""

# --- Fast method -------------------------------------------------------------------------
def count_inversions_fast(arr: List[int]) -> int:
    """
    Faster idea (O(n log n)): same structure as merge sort.
    While merging two sorted halves, if a right-half number is smaller than the
    current left-half number, it "jumps past" all remaining left-half numbers.
    Each jump adds that many inversions at once.
    """
    if len(arr) < 2: # if the array is less than 2 it doesn't need to go through this
        return 0
    a = arr[:]                 # work on a copy
    temporary = [0] * len(a) # => [0,0,0,0,0]
    return _sort_count(a, temporary, 0, len(a))


"""
===========================================================================================
PHASE 2: MERGE AND COUNT (Building back up)
===========================================================================================

Now we merge back together, counting inversions as we go!

-------------------------------------------------------------------------------------------
MERGE 1: Combine [2] and [3]
-------------------------------------------------------------------------------------------

Left:  [2]    i=0
Right: [3]    j=0
Result:[ ]    k=0

Step 1:
Compare 2 vs 3
2 ≤ 3, so take 2 from left
No inversion! (left element is smaller)

Result: [2]

Step 2:
Left is empty, copy remaining from right

Result: [2, 3]

Inversions from this merge: 0
Total inversions so far: 0

-------------------------------------------------------------------------------------------
MERGE 2: Left side is now [2, 3, 8] (we merged [2,3], then merge with [8])
-------------------------------------------------------------------------------------------

Left:  [2, 3]
Right: [8]

Comparing and merging:
- 2 ≤ 8 -> take 2 (no inversion)
- 3 ≤ 8 -> take 3 (no inversion)
- Left empty -> take 8

Result: [2, 3, 8]  <- Left side fully sorted

Inversions from this merge: 0
Total inversions so far: 0

-------------------------------------------------------------------------------------------
MERGE 3: Combine [6] and [1] (right side of original array)
-------------------------------------------------------------------------------------------

Left:  [6]    i=0
Right: [1]    j=0
Result:[ ]    k=0

Step 1:
Compare 6 vs 1
6 > 1, so take 1 from right

  INVERSION FOUND!
When we take from RIGHT instead of LEFT, it means the right element (1)
is SMALLER than ALL remaining elements in left half.

How many elements are left in left half?
(middle - i) = 1 element remaining (just the 6)

So we found 1 inversion: (6, 1)

Result: [1]
Inversions: +1

Step 2:
Right is empty, copy remaining from left

Result: [1, 6] <- Right side sorted

Inversions from this merge: 1
Total inversions so far: 1

"""
#----------------------------------------------------------------------------------------------
# Divides array and counts inversions in each half high - low = ?
def _sort_count(a: List[int], temporary: List[int], low: int, high: int) -> int:
    """
    Recursively counts inversions by dividing array in half.
    Returns total inversions found in the range [lo, hi).
    """
    # BASE CASE: single element (or empty) has no inversions
    if high - low <= 1: # Checking to see if we need to work today
        return 0 

    middle = (low + high) // 2 # We need to find the middle to part the array

    # Count inversions in three parts and breaking it into smaller pieces
    inversion = _sort_count(a, temporary, low, middle)              # 1. Left half inversions
    inversion += _sort_count(a, temporary, middle, high)            # 2. Right half inversions
    inversion += _merge_count(a, temporary, low, middle, high)      # 3. Cross inversions (between halves)

    return inversion

"""
-------------------------------------------------------------------------------------------
MERGE 4: THE BIG MERGE - Combine [2, 3, 8] and [1, 6]
-------------------------------------------------------------------------------------------

Left:  [2, 3, 8]    i=0
Right: [1, 6]       j=0
Result: []          k=0

   Left Half         Right Half
 |-----------|      |---------|
 | 2 | 3 | 8 |      |  1 | 6  |
 |-----------|      |---------|
   ^                  ^
   i                  j

Step 1: Compare 2 vs 1
2 > 1, so take 1 from right

  INVERSIONS FOUND! 
1 is smaller than ALL remaining left elements
How many left elements remain? (mid - i) = 3 elements (2, 3, 8)
So (2,1), (3,1), (8,1) are ALL inversions!

Result: [1, ?, ?, ?, ?]
Inversions: +3
Total so far: 1 + 3 = 4

   Left Half         Right Half
 |-----------|      |---------|
 | 2 | 3 | 8 |      |  1 | 6  |
 |-----------|      |---------|
   ^                       ^
   i                       j (moved)

-----------------------------------------------------------

Step 2: Compare 2 vs 6
2 ≤ 6, so take 2 from left
No inversion (left is smaller)

Result: [1, 2, ?, ?, ?]
Inversions: +0
Total so far: 4

   Left Half         Right Half
 |-----------|      |---------|
 | 2 | 3 | 8 |      |  1 | 6  |
 |-----------|      |---------|
       ^                   ^
       i                   j

-----------------------------------------------------------

Step 3: Compare 3 vs 6
3 <= 6, so take 3 from left
No inversion

Result: [1, 2, 3, ?, ?]
Inversions: +0
Total so far: 4

   Left Half         Right Half
 |-----------|      |---------|
 | 2 | 3 | 8 |      |  1 | 6  |
 |-----------|      |---------|
           ^               ^
           i               j

-----------------------------------------------------------

Step 4: Compare 8 vs 6
8 > 6, so take 6 from right

  INVERSION FOUND! 
6 is smaller than remaining left elements
How many left? (mid - i) = 1 element (just 8)
So (8,6) is an inversion!

Result: [1, 2, 3, 6, ?]
Inversions: +1
Total so far: 4 + 1 = 5

   Left Half         Right Half
 |-----------|      |---------|
 | 2 | 3 | 8 |      |  1 | 6  |
 |-----------|      |---------|
           ^                  ^
           i                  j (moved past end)

-----------------------------------------------------------

Step 5: Right side empty, copy remaining left

Result: [1, 2, 3, 6, 8]  <- Fully sorted!

Inversions from this merge: 4
Total inversions: 1 (from merge 3) + 4 (from merge 4) = 5
  
"""

#------------------------------------------------------------------------------------------------
# MERGE HELPER: Merges two sorted halves and counts cross-inversions
def _merge_count(a: List[int], temporary: List[int], low: int, middle: int, high: int) -> int:
    """
    Merges two sorted halves: a[low:middle] and a[middle:high].
    Counts inversions between the two halves while merging.
    Returns the number of cross-inversions found.
    """
    i, j, k = low, middle, low    # i = left pointer, j = right pointer, k = result pointer
    inversion = 0

    # Main merge loop: compare elements from left and right halves
    while i < middle and j < high:
        if a[i] <= a[j]:
            temporary[k] = a[i]; i += 1    # Take from left (no inversion)
        else:
            temporary[k] = a[j]; j += 1    # Take from right (inversions found!)
            inversion += (middle - i)      # KEY: All remaining left elements > a[j]
                                           # So we count (middle - i) inversions at once!
        k += 1 # pointer inside the temporary array, and when we loop we move k

    # Copy any leftovers from left half
    while i < middle:
        temporary[k] = a[i]; i += 1; k += 1

    # Copy any leftovers from right half
    while j < high:
        temporary[k] = a[j]; j += 1; k += 1

    # Write merged (sorted) range back to original array
    a[low:high] = temporary[low:high]

    return inversion

""" 
===========================================================================================
FINAL ANSWER: 5 inversions
===========================================================================================

SUMMARY OF HOW WE FOUND THEM:
1. Merge [6] and [1]: Found 1 inversion (6,1)
2. Merge [2,3,8] and [1,6]: Found 4 inversions (2,1), (3,1), (8,1), (8,6)

Total: 5 inversions 
"""

# --- Smart selector: chooses the best method based on array size ------------------
def count_inversions(arr: List[int]) -> tuple[int, str]:
    """
    Automatically picks the best algorithm based on input size:
    - Small arrays (≤2000): Uses simple O(n²) method (easy to verify)
    - Large arrays (>2000): Uses fast O(n log n) merge-sort method
    Returns (inversion_count, method_name).
    """
    CUTOFF = 2000    # Threshold for switching algorithms

    if len(arr) <= CUTOFF:
        return count_inversions_slow(arr), "Slow (O(n^2))"
    else:
        return count_inversions_fast(arr), "Fast (O(n log n))"


""" 
===========================================================================================
Why is this faster?
===========================================================================================

Slow Method (two loops):
- Checks EVERY pair individually
- For n=5: checks 10 pairs
- For n=100,000: checks ≈5 BILLION pairs 😱
- Time: O(n²)
- Space: O(1)

Fast Method (merge sort):
- Only checks pairs during merging
- Takes advantage of sorted halves
- When right < left, counts MULTIPLE inversions at once!
  (We don't check each one individually!)
- For n=5: ≈8 operations
- For n=100,000: ≈1.6 MILLION operations
- Time: O(n log n)
- Space: O(n)

===========================================================================================
KEY INSIGHT:
===========================================================================================

When merging two SORTED halves:
  Left: [2, 3, 8]  (already sorted)
  Right: [1, 6]    (already sorted)

If we pick from RIGHT (like picking 1):
  -> The picked element (1) is smaller than EVERYTHING still in left!
  -> We can count ALL those inversions at once: (mid - i)
  -> No need to check them individually!

===========================================================================================
"""

# --- Command-line interface ----------------------------------------------------
def main(argv: Iterable[str]) -> None:
    args = list(argv)

    if not args:
        args = ["testcase.txt", "challengedataset.txt"]

    for path in args:
        numbers = read_integers(path)
        inv, which = count_inversions(numbers)
        print("============================================================")
        print(f"{path}: {len(numbers)} Numbers\nInversions = {inv}\n{which}")

if __name__ == "__main__":
    main(sys.argv[1:])
