"""
Project 6: Knapsack
Group members: Sarah Burtenshaw
               Luke Anderson
               Taylor Hodson
               Spencer Rohwer
               
"""
""" 
Real-World Applications
DP Table --> If their small enough
- DNA Sequencing alignment
- Video Game AI
- Text Editor features
- Finance
- Manufacturing

Memorization (Top-Down DP)
- Compiler optimization
- Web caching
- Game Development
- Machine Learning
- Database Query
- Computer Graphics

Branch and Bound --> Optimization problems with large search spaces that need EXACT optimal solutions 
- Package Delivery
- Airline Crew Scheduling
- Warehouse picking optimization

Manufacturing
- Job shop scheduling
- Assembly line
- Resource allocation

Finance
- Portfolio optimization
- Capital budgeting        

When to Choose Each ↓
  Method	                                    Choose When...
DP Table	    |   Small problem, need all solutions, guarantee polynomial time
Memoization	    |   Large state space, need one solution, many states won't be visited
Branch & Bound	|   HUGE search space, need exact optimum, can calculate good bounds
    
"""

import time
from queue import PriorityQueue

"""──────────────────────────────────────────────────────────────────────────────────────────────────────────────"""
class Item:
    """
    Represents an item to be put into the knapsack
    """

    def __init__(self, value, weight):
        """
        Initializes an item object.

        Args:
            value (int): The value of an item
            weight (int): The weight of an item
        """
        self.value = value
        self.weight = weight
        self.ratio = value / weight

    def __repr__(self):
        """String representation of Item for debugging"""
        return f"Item(value={self.value}, weight={self.weight}, ratio={self.ratio:.2f})"

"""──────────────────────────────────────────────────────────────────────────────────────────────────────────────"""
class Node:
    """
    A node in the branch and bound tree.
    """

    def __init__(self, level, profit, weight, items, capacity):
        """
        Initializes a Node object.

        Args:
            level (int): The current level in the tree.
                Corresponds to the index of the last item considered.
                i.e. at level 1, item with index 0 was considered last.
                The root node has an index of -1.
            profit (int): The cumulative profit of items included so far.
            weight (int): THe cumulative weight of items included so far.
            items (list[Item]): The list of all items (pre-sorted by ratio).
            capacity (int): The maximum weight the knapsack can hold.
        """
        self.level = level
        self.profit = profit # value
        self.weight = weight
        self.items = items
        self.capacity = capacity
        # bound calculated to determine node priority
        self.bound = self.calculate_bound()

    def calculate_bound(self):
        """
        Calculates the upper bound for the total profit possible from this node.

        This uses the fractional knapsack greedy approach to find the
        absolute maximum value we could achieve if we were allowed to take
        fractions of the remaining items. We know that the optimal solution
        must be less than or equal to this fractional bound.

        Returns:
            float: The maximum potential profit from this node downward.
        """
        # base case: if current weight exceeds capacity, the bound is 0.
        if self.weight >= self.capacity:
            return 0

        profit_bound = self.profit # profit is "value"
        current_weight = self.weight
        new_index = self.level + 1  # index of next item to consider

        # full inclusion: add items fully as long as they fit completely into
        # the remaining capacity
        while (
            new_index < len(self.items)
            and current_weight + self.items[new_index].weight <= self.capacity
        ):
            current_weight += self.items[new_index].weight
            profit_bound += self.items[new_index].value
            new_index += 1

        # fractional inclusion: if there is still capacity left take a fraction
        # of the next item to fill the remaining capacity
        if new_index < len(self.items):
            remaining_weight = self.capacity - current_weight
            # add the fractional profit: (remaining weight) * (value/weight ratio)
            profit_bound += remaining_weight * self.items[new_index].ratio

        return profit_bound

    def __lt__(self, other):
        """
        Comparison needed for the PriorityQueue.

        PriorityQueue is a Min-Heap but we need a Max-Heap so we invert the comparison.
        A node is considered "less than" another if its bound is greater, moving it forward in
        the queue.

        Returns:
            bool: True if this node's bound is GREATER than the other node's bound.
        """
        # Node with higher bound treated as lower priority in the heap
        return self.bound > other.bound

    def __repr__(self):
        """String representation of Node for debugging."""
        return f"Node(level={self.level}, profit={self.profit}, weight={self.weight}, bound={self.bound:.2f})"

"""──────────────────────────────────────────────────────────────────────────────────────────────────────────────"""
def lets_read_these_text_files(file_path):
    with open(file_path, 'r') as file:
        lines = file.readlines()
        
        # Capacity and number of items
        requirements = lines[0].strip().split()
        capacity = int(requirements[0])
        number_of_items = int(requirements[1])
        
        # Our weight and values 
        values = []
        weights = []
        
        for i in range(1, number_of_items + 1):
            parts = lines[i].strip().split()
            value = int(parts[0])
            weight = int(parts[1])
            values.append(value)
            weights.append(weight)
        return capacity, number_of_items, values, weights
"""──────────────────────────────────────────────────────────────────────────────────────────────────────────────"""
    
def knapsack_dynamic_programming(capacity, number_of_items, values, weights):
    """
    Creating the Dynamic Programming table
    """
    """ 
   ┌─────────────────────────────────────────────────────────────────────────────────────────────────┐ 
   │ Line → 62 makes this                                                                            │  
   │   Items   | Capacity ────────────────────────→                                                  │
   │     ↓     |cap=0 cap=1 cap=2 cap=3 cap=4 cap=5                                                  │   
   │ ┌─────────┼────────────────────────────────────┐                                                │
   │ ⏐ items=0 │[  0] [  0] [  0] [  0] [  0] [  0] │                                                │
   │ | items=1 │[  0] [  0] [  0] [  0] [  0] [  0] │                                                │ 
   │ | items=2 │[  0] [  0] [  0] [  0] [  0] [  0] │                                                │
   │ | items=3 │[  0] [  0] [  0] [  0] [  0] [  0] │                                                │
   │ └─────────┴────────────────────────────────────┘                                                │
   │                                                                                                 │
   │ Then fills entire table systematically, row by row                                              │
   │                                                                                                 │
   │ Example                                                                                         │   
   │ capacity = 5                                                                                    │
   │ values  = [60, 100, 120] → (val)                                                                │ 
   │ weights = [1,   2,   3]  → (size))                                                              │
   │                                                                                                 │
   │ ┌──────────────────────────┐                                                                    │
   │ │  Item  │  Value  │ Size  │                                                                    │
   │ └────────└─────────└───────┘                                                                    │
   │ │   1    │   60    │   1   │                                                                    │  
   │ └────────└─────────└───────┘                                                                    │
   │ │   2    │   100   │   2   │                                                                    │ 
   │ └────────└─────────└───────┘                                                                    │
   │ │   3    │   120   │   3   │                                                                    │
   │ └────────└─────────└───────┘                                                                    │
   │                                                                                                 │ 
   │   Items   ⎪ Capacity max 5 ──────────────────→                                                  │
   │     ↓     ⎪cap=0 cap=1 cap=2 cap=3 cap=4 cap=5                                                  │
   │ ┌─────────┼────────────────────────────────────┐                                                │     
   │ ⎪ items=0 ⎪[  0] [  0] [  0] [  0] [  0] [  0] │                                                │
   │ ⎪ items=1 ⎪[  0] [ 60] [ 60] [ 60] [ 60] [ 60] │  ← Can take item 1 (size = 1)                  │
   │ ⎪ items=2 ⎪[  0] [ 60] [100] [160] [160] [160] │  ← Can take item 2 (size = 2) or both          │
   │ ⎪ items=3 ⎪[  0] [ 60] [100] [160] [180] [220] │  ← Can take item 3 (size = 3) + item 2         │
   │ └─────────┴────────────────────────────────────┘                                                │
   │                                                                                                 │
   │ At each cell dynamic_programming[size][val]:                                                    │
   │   - If current_weight[size] > val:                                                              │
   │         dynamic_programming[size][val] = dynamic_programming[size - 1][val] (can't take item)   │ 
   │   - Else:                                                                                       │
   │         dynamic_programming[size][val] = max(dynamic_programming[size - 1][val],                │
   │         value[size] + dynamic_programming[size - 1][val - weight[size]])                        │
   │                      (choose: don't take | take it)                                             │
   │                                                                                                 │
   │ Memory: O(items x capacity) - Stores ALL cells                                                  │
   │ Time: O(items x capacity) - Computes ALL cells                                                  │
   └─────────────────────────────────────────────────────────────────────────────────────────────────┘
    """    
    # val = capacity, size = items
    dynamic_programming = [[0 for cap in range(capacity + 1)] for items in range(number_of_items + 1)]
    
    # Fill in the DP table
    for size in range(1, number_of_items + 1):
        for val in range(1, capacity + 1):
            # Current item's value and weight
            current_value = values[size - 1]
            current_weight = weights[size - 1]
            
            # If the current item's weight is more than the capacity "val", cannot include it
            if current_weight > val:
                dynamic_programming[size][val] = dynamic_programming[size - 1][val]
            else:
                # Choose the maximum
                # 1. Don't take the item: dynamic_programming[size - 1][val]
                # 2. Take the item: current_value + dynamic_programming[size - 1][val - current_weight]
                dynamic_programming[size][val] = max(dynamic_programming[size - 1][val],
                                                      current_value + dynamic_programming[size - 1][val - current_weight])
    # Returning the maximum value --> the bottom right corner of table
    return dynamic_programming[number_of_items][capacity]


"""──────────────────────────────────────────────────────────────────────────────────────────────────────────────"""
def knapsack_memorization_iterative(capacity, number_of_items, values, weights):
    """ 
    Iterative memorization approach using a stack --> This is from chapter 8.4.2 (I added a screenshot to the readme)
    I hit a recursion depth issue with the challenge set, and using this way to fix the recursion 
    depth limit issues again. But this time I am using the solution the teacher mentioned
    last time for project 4, and this will add more memory for this huge dataset
    """
    """
    ┌───────────────────────────────────────────────────────────────────────────────┐
    │   ┌──────────────────────────┐                                                │ 
    │   │  Item  │  Value  │ Size  │                                                │ 
    │   └────────└─────────└───────┘                                                │ 
    │   │   1    │   60    │   1   │                                                │  
    │   └────────└─────────└───────┘                                                │  
    │   │   2    │   100   │   2   │                                                │
    │   └────────└─────────└───────┘                                                │ 
    │   │   3    │   120   │   3   │                                                │
    │   └────────└─────────└───────┘                                                │ 
    │    How it works                                                               │
    │    Example: solving (items = 3, capacity = 5)                                 │
    │                                                                               │
    │    Stack evolution (solving dependencies as needed):                          │ 
    │                                                                               │
    │    Step 1: Start         Step 2: Push deps      Step 3: Solve base            │ 
    │    ┌─────────┐          ┌─────────┐             ┌─────────┐                   │
    │    │ (3, 5)  │↓ push    │ (2, 2)  │ ↓ push      │         │ ↓ popped (2, 2)   │  
    │    └─────────┘          │ (2, 5)  │ ↓           │ (2, 5)  │ ↓                 │  
    │       Stack             │ (3, 5)  │ ↓           │ (3, 5)  │ ↓                 │
    │                         └─────────┘             └─────────┘                   │ 
    │                            Stack                   Stack                      │
    │                                                                               │
    │    Cache: {(2,2): 100, ... and so on....till we reach the end}                │
    ┌───────────────────────────────────────────────────────────────────────────────┐
    │    Each stack entry (val, size) means:                                        │  
    │    "What's max value with items 0..val and capacity size?"                    │ 
    │                                                                               │
    │    Process:                                                                   │
    │    1. Peek at top of stack                                                    │ 
    │    2. If dependencies ready → compute & cache result, pop                     │
    │    3. If dependencies missing → push them onto stack                          │
    │    4. Repeat until stack empty                                                │ 
    │                                                                               │ 
    │    Memory: O(cache size) - Only stores NEEDED cells                           │
    │    Time: O(items x capacity worst case) - But often much less!                │
    └───────────────────────────────────────────────────────────────────────────────┘
    """
     # ══════════════════════════════════════════════════════════════════════════════
    # Initialize cache to store computed results: {(item_index, capacity): max_value}
    cache = {} 
    
    # Start with the main problem: all items with full capacity
    stack = [(number_of_items, capacity)]
    
    # computing set is unused in our implementation but kept for reference
    computing = set()
    
    
    # Main loop - processing the problems until the stack is empty
    while stack:
        # Peek 👀 at top of stack (don't pop yet - might need to push dependencies)
        item_position, remaining_capacity = stack[-1] 
        
        # BASE CASE: No items or no capacity left = 0 value
        if item_position == 0 or remaining_capacity == 0:
            cache[(item_position, remaining_capacity)] = 0 
            stack.pop() 
            continue 
        
        
        # Already solved this subproblem - skip it
        if (item_position, remaining_capacity) in cache:
            stack.pop() 
            continue 
        
        
        # Get current item's properties (use index-1 because lists are 0-indexed)
        item_index = item_position - 1 # looking for the index number
        current_value = values[item_index] 
        current_weight = weights[item_index]
        
        # DECISION: Can this item fit?
        if current_weight > remaining_capacity:
            # TOO HEAVY - only one choice: skip this item
            dependency = (item_index, remaining_capacity)
            if dependency in cache:
                # Copy previous answer since we can't take this item
                cache[(item_position, remaining_capacity)] = cache[dependency]
                stack.pop()
            else:
                stack.append(dependency)    
        else:
            # FITS - two choices: take it or leave it
            dependency_1 = (item_index, remaining_capacity) # Don't take the item
            dependency_2 = (item_index, remaining_capacity - current_weight) # Do take the item and reduce the items weight
                
            if dependency_1 in cache and dependency_2 in cache:
                # Both ready - choose the better option
                dont_take = cache[dependency_1] # Example dependency_1 (don't_take) = 500
                take = current_value + cache[dependency_2] # Example dependency_2 (take) = 250
                # take = 100 + 250 = 350
                # max(500, 350) = 500 don't take the item
                cache[(item_position, remaining_capacity)] = max(dont_take, take)
                stack.pop()
            else:
                # Push missing dependencies onto the stack
                if dependency_1 not in cache:
                    stack.append(dependency_1)
                if dependency_2 not in cache:
                    stack.append(dependency_2)
    return cache[(number_of_items, capacity)]
    
"""──────────────────────────────────────────────────────────────────────────────────────────────────────────────"""
def convert_to_items(values, weights):
    """
    Convert separate values and weights lists into Item objects
    and sort them by value/weight ratio (descending order)

    Args:
        values: List of item values
        weights: List of item weights

    Returns:
        List of Item objects sorted by ratio (highest first)
    """
    items = []
    for i in range(len(values)):
        items.append(Item(values[i], weights[i]))

    # CRITICAL: Sort by ratio in descending order (best items first)
    items.sort(key=lambda item: item.ratio, reverse=True)

    return items

"""──────────────────────────────────────────────────────────────────────────────────────────────────────────────"""
def knapsack_branch_and_bound(capacity, items):
    """
    Calculates the maximum profit for the Knapsack problem using branch and bound.

    This function uses a PriorityQueue (based on Node.bound) to always explore
    the node that has the highest potential (bound) to yield a better solution.
    This prunes sub-optimal branches earlier.

    Args:
        capacity (int): The knapsack capacity
        items (list[Item]): List of items, pre-sorted by ratio

    Returns:
        int: maximum profit achievable
    """
    max_profit = 0  # stores the profit of the best solution found so far
    Q = PriorityQueue()

    # initialize search with root node
    current_node = Node(-1, 0, 0, items, capacity) # (level, value, weight, items, capacity)
    Q.put(current_node)

    while not Q.empty():
        # get node with highest potential profit
        current_node = Q.get()

        # PRUNING: if the maximum profit form this node is less than or equal
        # to the best profit we've already found, then this branch can be ignored.
        if current_node.bound <= max_profit:
            continue

        next_level = current_node.level + 1

        # check of we're at the end of the tree
        if next_level == (len(items)):
            # this node is a complete solution
            # update profit if this one is better
            if current_node.profit > max_profit:
                max_profit = current_node.profit
            continue  # move to next node in queue

        item = items[next_level]

        # BRANCH: include current item

        child_node_weight = current_node.weight + item.weight
        child_node_profit = current_node.profit + item.value

        # only proceed if capacity is not exceeded
        if child_node_weight <= capacity:
            child_node = Node(
                next_level, child_node_profit, child_node_weight, items, capacity
            )

            # update profit if this one is better
            if child_node_profit > max_profit:
                max_profit = child_node_profit

            # only add new node to the queue if it has the potential
            # to lead to a better solution than max_profit
            if child_node.bound > max_profit:
                Q.put(child_node)

        # BRANCH: exclude current item

        child_node_weight = current_node.weight
        child_node_profit = current_node.profit

        # no capacity check needed here since weight doesn't change

        child_node = Node(
            next_level, child_node_profit, child_node_weight, items, capacity
        )

        # only add new node to the queue if it has the potential
        # to lead to a better solution than max_profit
        if child_node.bound > max_profit:
            Q.put(child_node)

    return max_profit
    
"""──────────────────────────────────────────────────────────────────────────────────────────────────────────────"""
def main():
    # Test the test-case.txt file
    print()
    print("="*60)
    print(" "*15 + "Without Branch and Bound Method")
    print("="*60)
    print(" "*15 + "Testing with test-case.txt")
    capacity, number_items, values, weights = lets_read_these_text_files("test-case.txt")
    
    # Timing how long it will take to complete the task
    start_time = time.time()
    result = knapsack_dynamic_programming(capacity, number_items, values, weights)
    end_time = time.time()
    elapsed = end_time - start_time
    
    print("="*60)
    print("┃" + " "*14 + f"Knapsack Capacity: {capacity:,}" + " "*19 + "┃")
    print("┃" + " "*14 + f"Number of items: {number_items:,} " + " "*23 + "┃")
    print("┃" + " "*14 + f"Maximum Value: {result:,}" + " "*20 + "┃")
    print("┃" + " "*14 + "Expected Answer: 2,493,893" + " "*18 + "┃")
    print("┃" + " "*14 + f"Time to Complete: {elapsed:.4f}s" + " "*19 + "┃")
    print("="*60)
    
    print()
    print(" "*15 + "Testing with challenge-data-set.txt")
    capacity2, number_items2, values2, weights2 = lets_read_these_text_files("challenge-data-set.txt")
    
    # Timing how long it will take to complete the task
    start_time2 = time.time()
    result2 = knapsack_memorization_iterative(capacity2, number_items2, values2, weights2)
    end_time2 = time.time()
    elapsed2 = end_time2 - start_time2

    print("="*60)
    print("┃" + " "*14 + f"Knapsack Capacity: {capacity2:,}" + " "*16 + "┃")
    print("┃" + " "*14 + f"Number of items: {number_items2:,} " + " "*21 + "┃")
    print("┃" + " "*14 + f"Maximum Value: {result2:,}" + " "*20 + "┃")
    print("┃" + " "*14 + "Expected Answer: 4,243,395" + " "*18 + "┃")
    print("┃" + " "*14 + f"Time to Complete: {elapsed2:.4f}s" + " "*18 + "┃")
    print("="*60)
    print()
    print()
    print("="*60)
    print(" "*15 + "With Branch and Bound Method")
    print("="*60)
    """──────────────────────────────────────────────────────────────────────────────────────────────────────────────"""
    # test case execution with Branch and Bound
    # expected answer: 2,493,893
    print()
    print(" "*14 + "Testing with test-case.txt")
    capacity3, num_items3, values3, weights3 = lets_read_these_text_files("test-case.txt")

    # Convert values/weights to Item objects and sort by ratio
    items3 = convert_to_items(values3, weights3)

    start_time3 = time.time()
    max_value3 = knapsack_branch_and_bound(capacity3, items3)
    end_time3 = time.time()
    elapsed3 = end_time3 - start_time3

    print("=" * 60)
    print("┃" + " "*14 + f"Knapsack Capacity: {capacity3:,}" + " "*19 + "┃")
    print("┃" + " "*14 + f"Number of Items: {num_items3:,}" + " "*24 + "┃")
    print("┃" + " "*14 + f"Maximum Value: {max_value3:,}" + " "*20 + "┃")
    print("┃" + " "*14 + "Expected Answer: 2,493,893" + " "*18 + "┃")
    print("┃" + " "*14 + f"Time to Complete: {elapsed3:.4f}s" + " "*19 + "┃")
    print("=" * 60)

    # challenge dataset execution with Branch and Bound
    # expected answer: 4,243,395
    print()
    print(" "*14 + "Testing with challenge-data-set.txt")
    capacity4, num_items4, values4, weights4 = lets_read_these_text_files("challenge-data-set.txt")

    # Convert values/weights to Item objects and sort by ratio
    items4 = convert_to_items(values4, weights4)

    start_time4 = time.time()
    max_value4 = knapsack_branch_and_bound(capacity4, items4)
    end_time4 = time.time()
    elapsed4 = end_time4 - start_time4

    print("=" * 60)
    print("┃" + " "*14 + f"Knapsack Capacity: {capacity4:,}" + " "*16 + "┃")
    print("┃" + " "*14 + f"Number of Items: {num_items4:,}" + " "*22 + "┃")
    print("┃" + " "*14 + f"Maximum Value: {max_value4:,}" + " "*20 + "┃")
    print("┃" + " "*14 + "Expected Answer: 4,243,395" + " "*18 + "┃")
    print("┃" + " "*14 + f"Time to Complete: {elapsed4:.4f}s" + " "*19 + "┃")
    print("=" * 60)
    
if __name__ == "__main__":
    main()    