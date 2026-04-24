"""
Project 3:
Authors: Sarah Burtenshaw
         Luke Anderson
         Taylor Hodson
         Spencer Rohwer
QuickSort and Randomized Linear-Selection    
"""

import random
import time

def read_data_file(filename):
    """Read integers from one of the files, one per line"""
    with open(filename, 'r') as file:
        return [int(line.strip()) for line in file if line.strip()]


""" 
--------------------------------------------------------------------------
----------------------Using first element as pivot-------------------------

This is using the first element in the array which is on the left side
"""

def partition_first(arr, left, right):
    """
    Partition function for first-element as the pivot
    returns: (final_pivot_index, number_of_comparisons)
    Example array: [5, 2, 8, 1, 9]
    """    
    pivot = arr[left] # Choose first element as pivot
    i = left + 1 # Position where next small element should go
    comparisons = 0 # Count comparisons for analysis
    
    """
-------------------------------
 |-------------------|
 | 5 | 2 | 8 | 1 | 9 | Original Array
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
   ^ 
   p
"""
    
    # j is the scanner moving through the array
    # i = position where the next small element should go
    for j in range(left + 1, right + 1): # j goes through each element
        comparisons += 1 # count this comparison
        if arr[j] < pivot: # Is current element smaller than pivot?
            # If yes swap it to position i, than move i forward
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
    """
-------------------------------------------------------------------------------------------
 |-------------------|
 | 5 | 2 | 8 | 1 | 9 | Original Array
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
   ^  ^ ^
   p  i j
i & j = 1
pivot(p) = 5
2 < 5, but 2 will stay at index 1
---------------------------------------------------------------
 |-------------------|
 | 5 | 2 | 8 | 1 | 9 | After swap
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
   ^      ^ ^
   p      i j

i = 2
j = 2
pivot = 0
8 > 5
Next j is going to 8 and compare it to the pivot point 5. 
8 is greater than 5 so 8 will stay where it is.
---------------------------------------------------------
 |-------------------|
 | 5 | 2 | 8 | 1 | 9 | After swap
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
   ^       ^   ^
   p       i   j

i = 2
j = 3
pivot = 0
1 < 5
It swaps j to i for the 1 and pushes up 8
-----------------------------------------------------------
 |-------------------|
 | 5 | 2 | 1 | 8 | 9 | After swap
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
   ^           ^   ^
   p           i   j
i = 3
j = 4
pivot = 0
9 > 5   
j moves to 9 and compares it to the pivot point and finds that 9 is great than 5
so 9 stays where it is.  
    """            
    # Put pivot in its correct position
    arr[left], arr[i - 1] = arr[i - 1], arr[left]
    return i - 1, comparisons    
"""
Final pivot swap. Move from index 0 to index 2.
That is the middle index which is 2

| Left  | Pivot | Right |
|-----------------------|
| 1 , 2 |   5   | 8, 9  |
|-------|-------|-------|

Now we are going to repeat the process all over again. Since this is a divide and conquer algorithm

 | Left  |
 |-------|
 | 1 , 2 |
 |-------|
   ^  ^ ^
   p  i j
   
i & j = 1
pivot = 0   
2 > 1. so everything will stay
-----------------------------------------------------------

 | Right  |
 |--------|
 | 8 , 9  |
 |--------|
   ^  ^ ^
   p  i j

i & j = 1
pivot = 0      
8 < 9. so no swap happens
------------------------------------------------------------------------------------
We will bring back together the sorted list on the right and left and we get 
[1, 2, 5, 8, 9] 😁
"""
            
def quicksort_first_pivot(arr, left=0, right=None):
    """ 
    Quicksort using the FIRST element as pivot.
    Returns: total number of comparisons made
    """
    """Step 1: Handles initial call
        Getting the number of positions
       [5, 2, 8, 1, 9]
        ^-----------> = 5 - 1 = 4 (last indexes)
    """
    if right is None:
        right = len(arr) - 1
    
    """Step 2: Stop recursion
       When we get to single elements
    """    
    # BASE CASE
    if left >= right:
        return 0 # 0 or 1 element + already sorted
    
    """Step 3: Partition, split the array around a pivot
       Returns: pivots final position + comparison count.
       | 1, 2 | 5 | 8, 9 |
       -------->^ pivot index 2 and comparisons = 4
        """
    # PARTITION STEP
    pivot_index, comparisons = partition_first(arr, left, right)
    
    """
    Step 4: 
    Sort Left side: Everything before pivot
    [1, 2]
    Sort Right side: Everything after pivot
    [8, 9]
    """
    # RECURSIVE CALLS
    left_comparisons = quicksort_first_pivot(arr, left, pivot_index - 1)
    right_comparisons = quicksort_first_pivot(arr, pivot_index + 1, right)
    
    
    """Step 5: Combine: Add up all comparisons from this level + both recursive calls
       Bring back together final sorted array [1, 2, 5, 8, 9]
    """
    # Combining COMPARISON COUNTS and track the total number of comparisons
    #made during the entire sorting process
    return comparisons + left_comparisons + right_comparisons

""" 
--------------------------------------------------------------------------
----------------------Using last element as pivot-------------------------

"""

"""
This is using the last element in the array which is on the right side
"""

def partition_last(arr, left, right):
    """ 
    Partition function for last-element pivot strategy
    Returns: (final_pivot_index, number_of_comparisons)
    
Example array: [9, 2, 8, 1, 5]
-------------------------------
 |-------------------|
 | 9 | 2 | 8 | 1 | 5 | Original Array
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
                   ^ 
                   p  
    """
    pivot = arr[right] # Choose Last element as pivot
    i = left # Position where next small element should go
    comparisons = 0 # Count the comparisons
    
    # Loop through all elements EXCEPT the last one (Which is the pivot point)
    for j in range(left, right):
        comparisons += 1
        if arr[j] < pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1

    """ 
-------------------------------
 |-------------------|
 | 9 | 2 | 8 | 1 | 5 | Original Array
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
  ^ ^              ^ 
  i j              p  

pivot(p) = 5 (index 4)
i & j = 0
pivot will be compared to j, 
9 > 5
9 will stay at index 
----------------------------------------------
 |-------------------|
 | 9 | 2 | 8 | 1 | 5 | After swap
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
   ^   ^           ^ 
   i   j           p  
i = 0
j = 1
2 < 5
9 and 2 will swap places
-------------------------------------------------------
 |-------------------|
 | 2 | 9 | 8 | 1 | 5 | After swap
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
       ^   ^       ^ 
       i   j       p  
i = 1
j = 2
8 > 5
8 will stay where it is
---------------------------------------------------------   
 |-------------------|
 | 2 | 9 | 8 | 1 | 5 | After swap
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
       ^       ^   ^ 
       i       j   p  
i = 1
j = 3
1 < 5
9 and 1 will swap   
after --> [2, 1, 8, 9, 5]
--------------------------------------------------------
 |-------------------|
 | 2 | 1 | 8 | 9 | 5 | After swap
 |-------------------|
 | 0 | 1 | 2 | 3 | 4 | Index
 |-------------------|
           ^   ^   ^ 
           i   j   p 
           
Reached the end of the array
    """
            
    # Put the pivot in its correct position
    arr[i], arr[right] = arr[right], arr[i]
    return i, comparisons

""" 
---------------------------------------------------------
Final pivot swap: index 4 will move to index 2
Moving to the middle of the index array

| Left  | Pivot | Right |
|-----------------------|
| 2 , 1 |   5   | 9, 8  |
|-------|-------|-------|

then we divide and conquer again
---------------------------------------------------------

 | Left  |
 |-------|
 | 2 , 1 |
 |-------|
  ^ ^  ^
  i j  p
  
i & j = 0
pivot = 1    
1 is less than 2, so 2 and 1 will swap places
-----------------------------------------------------------

 | Right |
 |-------|
 | 9 , 8 |
 |-------|
  ^ ^  ^
  i j  p
  
i & j = 0
pivot = 1  
9 is greater than 8 so they will swap places
------------------------------------------------------------
Bring back together and we get a sorted list
[1, 2, 5, 8, 9] 😁
"""

def quicksort_last_pivot(arr, left=0, right=None):
    """
    QuickSort using the LAST element as pivot.
    Uses partition_last() to partition around the last element.
    Returns: total number of comparisons made
    """
    """ Step 1: Getting position
        [9, 2, 8, 1, 5]
        -------------> 5 - 1 = 4 (total indexes)
    """
    if right is None:
        right = len(arr) - 1

    """Step 2: Stop recursion
       When we get to single elements
    """
    # Base Case:
    if left >= right:
        return 0 # 0 or 1 element = already sorted

    """Step 3: Returns: pivots final position + comparison count.
       | 1, 2 | 5 | 8, 9 |
                ^<------ pivot index and comparisons"""
    # Partition Step (using last-element partition)
    pivot_index, comparisons = partition_last(arr, left, right)
    
    
    """
    Step 4: 
    Sort Left side: Everything before pivot
    [2, 1]
    Sort Right side: Everything after pivot
    [9, 8]
    """
    # Recursive calls
    left_comparisons = quicksort_last_pivot(arr, left, pivot_index - 1)
    right_comparisons = quicksort_last_pivot(arr, pivot_index + 1, right)
    
    """Step 5: Combine: Add up all comparisons from this level + both recursive calls
       Bring back together final sorted array [1, 2, 5, 8, 9]
    """
    return comparisons + left_comparisons + right_comparisons


""" 
------------------------------------------------------------------------------------------------
-----------------Median-of-3 of First, Middle and Last element as pivot-------------------------

"""

def median_of_three(arr, left, right):
    """ 
    Find the median of first, middle, and last elements
    Returns the INDEX of the median element
    
    This is using the first, middle, and last element in the array
    Then finds the median of the 3 values

     [9, 1, 8, 2, 7, 3, 6]
 |---------------------------|
 | 9 | 1 | 8 | 2 | 7 | 3 | 6 | Original Array
 |---------------------------|
 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | Index
 |---------------------------|
first element = 9
last element = 6
middle element = 2
median = 6 --> pivot choice
    """
    mid = (left + right) // 2
    
    # Get the three values
    first_value = arr[left]
    middle_value = arr[mid]
    last_value = arr[right]
    
    # Find which index has the median value
    if first_value <= middle_value <= last_value or last_value <= middle_value <= first_value:
        return mid
    elif middle_value <= first_value <= last_value or last_value <= first_value <= middle_value:
        return left
    else:
        return right
    

def partition_median_of_three(arr, left, right):
    """ 
    Partition function for median-of-3 pivot strategy
    Returns: (final_pivot_index, number_of_comparisons)
    first element = 9
    last element = 6
    middle element = 2
    median = 6 --> pivot choice
    [9, 1, 8, 2, 7, 3, 6]
    """
    # Find the median of the first, middle, and last
    median_index = median_of_three(arr, left, right)
    
    # Swap median to first position
    arr[left], arr[median_index] = arr[median_index], arr[left]
    
    # Now use first-element partitioning (since median is now first)
    pivot = arr[left]
    i = left + 1
    comparisons = 0
    
    for j in range(left + 1, right + 1):
        comparisons += 1
        if arr[j] < pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
    """
Now we have our median we will do first element
sorting algorithm. index 6 will swap with index 0 to meet the requirements

 |---------------------------|
 | 6 | 1 | 8 | 2 | 7 | 3 | 9 | After swap
 |---------------------------|
 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | Index
 |---------------------------|
   ^  ^ ^                       
   p  i j                      

i & j = 1
pivot = 0     
1 < 6 , but will stay index 1
-------------------------------------------------
 |---------------------------|
 | 6 | 1 | 8 | 2 | 7 | 3 | 9 | After swap
 |---------------------------|
 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | Index
 |---------------------------|
   ^  ^    ^                     
   p  i    j                   

i = 1
j = 2
pivot = 0     
8 > 6
8 will stay at index 2
---------------------------------
 |---------------------------|
 | 6 | 1 | 8 | 2 | 7 | 3 | 9 | After swap
 |---------------------------|
 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | Index
 |---------------------------|
   ^       ^   ^                     
   p       i   j                 
  
i = 2
j = 3
pivot = 0     
2 < 6. index 3 will move to index 2 and swap places
-------------------------------------------
 |---------------------------|
 | 6 | 1 | 2 | 8 | 7 | 3 | 9 | After swap
 |---------------------------|
 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | Index
 |---------------------------|
   ^           ^   ^                     
   p           i   j     
       
i = 3
j = 4
pivot = 0          
7 > 6. 7 will stay at index 4
-------------------------------------------------  
 |---------------------------|
 | 6 | 1 | 2 | 8 | 7 | 3 | 9 | After swap
 |---------------------------|
 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | Index
 |---------------------------|
   ^           ^       ^                     
   p           i       j   
       
i = 3
j = 5
pivot = 6          
3 < 6. index 5 will move to index 3
--------------------------------------------------
 |---------------------------|
 | 6 | 1 | 2 | 3 | 7 | 8 | 9 | After swap
 |---------------------------|
 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | Index
 |---------------------------|
   ^               ^       ^                     
   p               i       j 
           
i = 4
j = 6
pivot = 0              
9 > 6. 9 will stay index 6"""
            
    # Put pivot in correct position
    arr[left], arr[i - 1] = arr[i - 1], arr[left]
    
    return i - 1, comparisons
""" Final pivot swap: index 0 will move to index 3
middle of the index array

| Left  | Pivot | Right |
|-----------------------|
| 3,1,2 |   6   | 7,8,9 |
|-------|-------|-------|

then we divide and conquer again
---------------------------------------------------------
First = 3
Last = 2
Middle = 1
Median = 2

 |  Left   |
 |---------|
 | 2, 1, 3 |
 |---------|
  ^  ^ ^
  p  i j

i = 1
j = 1
pivot = 0     
goes through i, j = 1, 1 < 2. 1 will stay where its at

 |  Left   |
 |---------|
 | 2, 1, 3 |
 |---------|
  ^  ^   ^
  p  i   j
    
i = 1
j = 2
pivot = 0      
3 > 2. No change will happen
Final pivot swap: index 0 will move to index 1. 
  [1, 2, 3]
-----------------------------------------------------------
First = 7
Last = 8
Middle = 9
Median = 8

 |  Right  |
 |---------|
 | 8, 7, 9 |
 |---------|
  ^  ^ ^
  p  i j

i = 1
j = 1
pivot = 0    
7 < 8. No swap happens
 |  Right  |
 |---------|
 | 8, 7, 9 |
 |---------|
   ^  ^  ^
   p  i  j 

i = 1
j = 2
pivot = 0       
9 > 8. No swap happens
Final pivot swap: moves to index 1.
[7, 8, 9]  
--------------------------------------------------------
bring back together and we have 
[1, 2, 3, 6, 7, 8, 9] 😁"""                

def quicksort_median_of_three(arr, left=0, right=None):
    """
    QuickSort using median-of-3 pivot strategy
    Returns: total number of comparisons made
    [9, 1, 8, 2, 7, 3, 6]
    -------------------> positions = 7 - 1 = 6 indexes
    """    
    if right is None:
        right = len(arr) - 1
    
    """Stop recursion
       When we get to single elements
    """ 
    # Base Case
    if left >= right:
        return 0 # 0 or 1 element = already sorted
    
    """
    Reference: Lines 520-528
    Left side: [2, 1, 3]
    Right side: [7, 8, 9]
    """
    # Partition Step (using median-of-3)
    pivot_index, comparisons = partition_median_of_three(arr, left, right)
    
    """
    Reference: lines 530-589
    """
    # Recursive Calls
    left_comparisons = quicksort_median_of_three(arr, left, pivot_index - 1)
    right_comparisons = quicksort_median_of_three(arr, pivot_index + 1, right)
    
    """bring back together and we have [1, 2, 3, 6, 7, 8, 9]"""
    return comparisons + left_comparisons + right_comparisons

"""
QuickSort Time Complexity Analysis

| Case           | Time Complexity   | When it happens
|----------------|-------------------|--------------------------------------
| BEST CASE      | O(n log n)        | Pivot always divides array in half
|----------------|-------------------|-------------------------------------- 
| AVERAGE CASE   | O(n log n)        | Random Pivots on random data
|----------------|-------------------|--------------------------------------
| WORST CASE     | O(n^2)            | Pivot is always smallest/largest

Why? 
- Each partition level does n comparisons (goes through the whole array)
- Best/Average: log n levels deep (dividing by 2 each time)
    - Total: n x log n = O(n log n)
- Worst: n levels deep (array only shrinks by 1 each time)
    - Total: n + (n-1) + (n-2) + ... + 1 = n^2/2 = O(n^2)
    
When does worst case happen?
- First-element pivot: already sorted array --> always picks smallest
- Last-element pivot: reverse sorted array --> always picks largest
- Median-of-three: Much harder to hit worst case (needs specific pattern)  

Space Complexity: O(n log n) average - recursion stack depth  
"""     

""" 
------------------------------------------------------------------------
--------------------Randomized Selection Algorithm----------------------
Find the 4th smallest element in [9, 1, 8, 2, 7, 3, 6]
"""


def randomized_select(arr, left, right, k):
    
    """
    Find the k-th smallest element in arr[left:right+1]
      
      Args:
          arr: The array to search in 
          left: Start index
          right: End index
          k: Which smallest element to find (1-indexed)
          
      Returns:
          The k-th smallest element
    ------------------------------------------------------------------      
    If there's only one element, that must be the answer --> return it
       Must be the k-th smallest
       [9, 1, 8, 2, 7, 3, 6]
       ^------------------^
    left=0             right=6 (7 elements)
    
       left ≠ right (0 ≠ 6)  
       [9, 1, 8, 2, 7, 3, 6]
        ^------> ^ <------^        
         Left=3  ==  Right=3 (1 element)
    return arr[3] = 2     
    """
    # Base Case
    if left == right:
        return arr[left] # We are trying to find the 1 element we have been looking for
    
    # Randomly choose a pivot and swap it to first position
    random_index = random.randint(left, right)
    arr[left], arr[random_index] = arr[random_index], arr[left]
    
    """
Find the 4th smallest element in [9, 1, 8, 2, 7, 3, 6]
k = 4


Step 1: Random Pivot Selection

    [9, 1, 8, 2, 7, 3, 6]
 |---------------------------|
 | 9 | 1 | 8 | 2 | 7 | 3 | 6 | Original array
 |---------------------------|
 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | Index
 |---------------------------|
                           ^
                           Random pivot (6 at index 6)  """
    
    # Partition using first element (which is now our random pivot)
    pivot_index, _ = partition_first(arr, left, right)
    
    """ 
 |---------------------------|
 | 6 | 1 | 8 | 2 | 7 | 3 | 9 | After swap
 |---------------------------|
 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | Index
 |---------------------------| 
   ^  
   p
Swap arr[0] and arr[6]   
----------------------------------------------------------------------  
----------------------------------------------------------------------  
  Step 2: Partition Around Pivot (6)

  After swapping pivot to first position:
   |---------------------------|
   | 6 | 1 | 8 | 2 | 7 | 3 | 9 | Array state
   |---------------------------|
   | 0 | 1 | 2 | 3 | 4 | 5 | 6 | Index
   |---------------------------|
     ^  ^ ^
     p  i j

  pivot = 6 (at index 0)
  i = 1 (position for next small element)
  j = 1 (scanner)
  -------------------------------------------------------
  Iteration 1: j = 1
  Compare: arr[1] = 1 < 6? YES
  Action: Swap arr[i] with arr[j] → swap(arr[1], arr[1]) - no change
  Increment i → i = 2

   |---------------------------|
   | 6 | 1 | 8 | 2 | 7 | 3 | 9 |
   |---------------------------|
   | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
   |---------------------------|
     ^       ^   ^
     p       i   j
  -------------------------------------------------------
  Iteration 2: j = 2
  Compare: arr[2] = 8 < 6? NO
  Action: No swap, 8 stays where it is

   |---------------------------|
   | 6 | 1 | 8 | 2 | 7 | 3 | 9 |
   |---------------------------|
   | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
   |---------------------------|
     ^       ^       ^
     p       i       j
  -------------------------------------------------------
  Iteration 3: j = 3
  Compare: arr[3] = 2 < 6? YES
  Action: Swap arr[i] with arr[j] → swap(arr[2], arr[3])
          8 and 2 swap places
  Increment i → i = 3

  Before swap:
   |---------------------------|
   | 6 | 1 | 8 | 2 | 7 | 3 | 9 |
   |---------------------------|

  After swap:
   |---------------------------|
   | 6 | 1 | 2 | 8 | 7 | 3 | 9 |
   |---------------------------|
   | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
   |---------------------------|
     ^           ^   ^
     p           i   j
  -------------------------------------------------------
  Iteration 4: j = 4
  Compare: arr[4] = 7 < 6? NO
  Action: No swap, 7 stays where it is

   |---------------------------|
   | 6 | 1 | 2 | 8 | 7 | 3 | 9 |
   |---------------------------|
   | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
   |---------------------------|
     ^           ^       ^
     p           i       j
  -------------------------------------------------------
  Iteration 5: j = 5
  Compare: arr[5] = 3 < 6? YES
  Action: Swap arr[i] with arr[j] → swap(arr[3], arr[5])
          8 and 3 swap places
  Increment i → i = 4

  Before swap:
   |---------------------------|
   | 6 | 1 | 2 | 8 | 7 | 3 | 9 |
   |---------------------------|

  After swap:
   |---------------------------|
   | 6 | 1 | 2 | 3 | 7 | 8 | 9 |
   |---------------------------|
   | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
   |---------------------------|
     ^               ^       ^
     p               i       j
  -------------------------------------------------------
  Iteration 6: j = 6
  Compare: arr[6] = 9 < 6? NO
  Action: No swap, 9 stays where it is

   |---------------------------|
   | 6 | 1 | 2 | 3 | 7 | 8 | 9 |
   |---------------------------|
   | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
   |---------------------------|
     ^               ^       ^
     p               i       j

  Loop ends (j reached right)
  -------------------------------------------------------
  Final Step: Put pivot in correct position
  Swap arr[0] with arr[i-1] → swap(arr[0], arr[3])
  6 and 3 swap places

  Before final swap:
   |---------------------------|
   | 6 | 1 | 2 | 3 | 7 | 8 | 9 |
   |---------------------------|

  After final swap:
   |---------------------------|
   | 3 | 1 | 2 | 6 | 7 | 8 | 9 |
   |---------------------------|
   | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
   |---------------------------|
   |<- LEFT ->| ^  |<- RIGHT ->|
               pivot at index 3

  Elements < 6: [3, 1, 2]
  Pivot: 6
  Elements > 6: [7, 8, 9]

  Partition complete!
  pivot_index = 3
   """
    
    # Determine which side contains out k-th element
    if k == pivot_index - left + 1:
        return arr[pivot_index] # Found it
    elif k < pivot_index - left + 1: # Calculating the pivots position in the current subarray
        # k-th smallest is in left side
        return randomized_select(arr, left, pivot_index - 1, k)
    else:
        # k-th smallest is in right side
        new_k = k - (pivot_index - left + 1)
        return randomized_select(arr, pivot_index + 1, right, new_k)
"""
Step 3: Decision - Is k found?

  After partition, we have:
   |---------------------------|
   | 3 | 1 | 2 | 6 | 7 | 8 | 9 |
   |---------------------------|
   | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
   |---------------------------|
                 ^
              pivot_index = 3

  -------------------------------------------------------
  Calculate the pivot's position in current subarray:

  position = pivot_index - left + 1
  position = 3 - 0 + 1
  position = 4

  This means 6 is the 4th smallest element in our current subarray

  -------------------------------------------------------
  Compare k to position:

  We're looking for k = 4
  Pivot is at position = 4

  Check 1: Is k == position?
           Is 4 == 4? YES! ✓

  -------------------------------------------------------
  DECISION: FOUND IT!

  Since k == position, the pivot IS the k-th smallest element!

  Return arr[pivot_index]
  Return arr[3] = 6

  -------------------------------------------------------
  Note: If k ≠ position, we would do one of these:

  If k < position (example: k=2, position=4):
    - The k-th element is SMALLER than the pivot
    - Search LEFT side only: [3, 1, 2]
    - Keep same k value
    - Call: randomized_select(arr, 0, 2, 2)

  If k > position (example: k=6, position=4):
    - The k-th element is LARGER than the pivot
    - Search RIGHT side only: [7, 8, 9]
    - Adjust k: new_k = k - position = 6 - 4 = 2
    - Call: randomized_select(arr, 4, 6, 2)
    - (Find 2nd smallest in right side)

  But in our case, k == position, so we're done!  """

def find_kth_smallest(arr, k):
    # If we don't do this when I run the code it will modify the original array
    arr_copy = arr.copy() # Don't modify the original array
    return randomized_select(arr_copy, 0, len(arr_copy) - 1, k)

""" 
Randomized Selection Time Complexity

| Case           | Time Complexity   | Why
|----------------|-------------------|--------------------------------------
| BEST CASE      | O(n)              | Pivot always divides perfectly
|----------------|-------------------|-------------------------------------- 
| AVERAGE CASE   | O(n)              | Expected Performance
|----------------|-------------------|--------------------------------------
| WORST CASE     | O(n^2)            | Always pick worst pivot (very rare with random)

Why O(n) on average?
Each Recursion only searches one side, not both
Level 1: n comparisons
Level 2: n/2 comparisons (only searches one side)
Level 3: n/4 comparisons

Total: n + n/2 + n/4 + .... ≈ 2n = O(n)

Space Complexity: O(log n) average - recursion stack depth
"""



def main():
    """
    Main testing function for QuickSort and Randomized Selection algorithms.
    Tests both algorithms on known cases and challenge datasets.
    """
    print("=== QuickSort and Selection Implementation ===")
    print()

    # ============================================================================
    # PART 1: QuickSort Testing on Known Cases
    # ============================================================================
    # Test QuickSort with three different pivot strategies on small datasets
    # to verify correctness by comparing actual vs expected comparison counts
    print("=== QUICKSORT TESTS ===")

    # known_cases format: (filename, array_size, [expected_comparisons])
    # expected_comparisons = [first_pivot, last_pivot, median_of_3]
    known_cases = [
        ("quicksort-test/testcase1.txt", 10, [25, 29, 21]),
        ("quicksort-test/testcase2.txt", 100, [620, 592, 502]),
    ]

    # Loop through each test case file
    for filename, size, expected_comparisons in known_cases:
        print(f"\nTesting {filename} ({size} elements):")

        # Read the test data from file (one integer per line)
        test_data = read_data_file(filename)

        # Define the three pivot strategies we're testing
        strategies = ["First Element", "Last Element", "Median-of-3"]

        # List of corresponding QuickSort functions
        functions = [quicksort_first_pivot, quicksort_last_pivot, quicksort_median_of_three]

        # Test each pivot strategy on this dataset
        for i, (name, func) in enumerate(zip(strategies, functions)):
            # Make a copy so we don't modify the original data
            arr_copy = test_data.copy()

            # Measure time: start timer
            start_time = time.time()

            # Run QuickSort and get comparison count
            comparisons = func(arr_copy)

            # Measure time: end timer
            end_time = time.time()
            elapsed = (end_time - start_time) * 1000  # Convert to milliseconds

            # Get the expected comparison count for this strategy
            expected = expected_comparisons[i]

            # Display results: actual vs expected comparisons + time
            print(f"  {name}: {comparisons} comparisons (expected: {expected}) - Time: {elapsed:.4f} ms")

    # ============================================================================
    # PART 2: QuickSort Challenge Set (Large Dataset)
    # ============================================================================
    # Test QuickSort on a larger dataset (10,000 elements)
    # This shows how different pivot strategies perform on real-world sized data
    print("\n--- Challenge Set (10,000 elements) ---")
    print("Loading challengeset.txt...")

    # Load the challenge dataset (integers 1-10,000 in some order)
    challenge_data = read_data_file("quicksort-test/challengeset.txt")
    print(f"Array size: {len(challenge_data)}")

    # Same three pivot strategies
    strategies = ["First Element", "Last-Element", "Median-of-3"]
    functions = [quicksort_first_pivot, quicksort_last_pivot, quicksort_median_of_three]

    print("\nQuickSort Comparison Results:")
    # Test each strategy on the large dataset
    for name, func in zip(strategies, functions):
        print(f"  Running {name} pivot...")

        # Make a copy to preserve original data
        arr_copy = challenge_data.copy()

        # Time the sorting operation
        start_time = time.time()
        comparisons = func(arr_copy)
        end_time = time.time()
        elapsed = (end_time - start_time) * 1000  # Convert to milliseconds

        # Display comparison count and runtime
        # No "expected" here - we just want to see which strategy is most efficient
        print(f"  {name}: {comparisons} comparisons - Time: {elapsed:.4f} ms") 

#--------------------------------------------------------------------------------------------

    print("\n" + "=" * 60)
    print("=== RANDOMIZED SELECTION TESTS ===")

    # ============================================================================
    # PART 3: Randomized Selection on Known Cases
    # ============================================================================
    # Test the randomized selection algorithm (find k-th smallest element)
    # This is much faster than sorting when you only need one specific element
    print("\n--- Known Test Cases ---")

    # selection_cases format: (filename, array_size, k)
    # k = which smallest element to find (e.g., k=5 means 5th smallest = median of 10)
    selection_cases = [
        ("randomized-linear/testcase1.txt", 10, 5), # Median of 10
        ("randomized-linear/testcase2.txt", 100, 50), # Median of 100
    ]

    # Loop through each test case
    for filename, size, median_k in selection_cases:
        print(f"\nTesting {filename} ({size} elements:")

        # Read test data from file
        test_data = read_data_file(filename)

        # Use randomized selection to find the k-th smallest element
        start_time = time.time()
        median = find_kth_smallest(test_data, median_k)
        end_time = time.time()
        elapsed = (end_time - start_time) * 1000  # Convert to milliseconds

        # Verify correctness: sort the array and check if we got the right answer
        sorted_data = sorted(test_data)
        expected_median = sorted_data[median_k - 1]  # -1 because list is 0-indexed

        # Display results
        print(f"  {median_k}th smallest (median): {median}")
        print(f"  Expected: {expected_median}")
        print(f"  Correct: {median == expected_median}")
        print(f"  Time: {elapsed:.4f} ms")

    # ============================================================================
    # PART 4: Randomized Selection Challenge Set (Very Large Dataset)
    # ============================================================================
    # Test randomized selection on a massive dataset (100,000 elements)
    # Elements are 10-digit numbers formed from the digits of pi
    # This demonstrates O(n) linear time performance on large data
    print("\n--- Challenge Set (100,000 elements from pi) ---")
    print("Loading challengeset.txt...")

    # Load challenge dataset (100,000 ten-digit numbers from pi)
    challenge_data = read_data_file("randomized-linear/challengeset.txt")
    print(f"Array size: {len(challenge_data)}")

    # Find the median (middle element when sorted)
    # For 100,000 elements, median is the 50,000th smallest
    median_k = len(challenge_data) // 2
    print(f"\nFinding median ({median_k}th smallest element)...")

    # Run randomized selection to find the median
    start_time = time.time()
    median = find_kth_smallest(challenge_data, median_k)
    end_time = time.time()
    elapsed = (end_time - start_time) * 1000  # Convert to milliseconds

    # Display results
    # Notice: 100,000 elements processed in just a few milliseconds!
    # This demonstrates O(n) linear time - much faster than sorting O(n log n)
    print(f"  Median (element {median_k}): {median}")
    print(f"  Time: {elapsed:.4f} ms")
    print(f"  Time in seconds: {elapsed / 1000:.4f} s")


if __name__ == "__main__":
    main()