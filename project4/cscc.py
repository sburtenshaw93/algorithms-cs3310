"""
Computing Strongly Connected Components
Project 4
Author: Sarah Burtenshaw
"""
import pathlib
from typing import List, Iterable
import re
import sys
import time

# Increase recursion limit for large graphs
# To handle the challengeset.txt amounts
sys.setrecursionlimit(1_000_000)


# --- Reading numbers from files ------------------------------------------------
# Regex being defensive if there is a negative number
_NUMBER_RE = re.compile(r"-?\d+")

def read_integers(path: str | pathlib.Path) -> List[int]:
    """
    Read integers from a text file and return them as a list.
    Works for: one number per line OR numbers separated by spaces/commas.
    """
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")
    return [int(m.group()) for m in _NUMBER_RE.finditer(text)]

""" 
Visual Graph from testcase1.txt
1 4
2 8
3 6
4 7
5 2
6 9
7 1
8 5
8 6
9 7
9 3
---------------------------------------------------------------------
Edges are arrows: ←↓→↑
Vertices are the numbers: 1,2,3,4 etc.

      |---| 
      | 5 | ↰
      |---| | 
        ↓   |
        ↓   |              |---|
      |---| |          ← ← | 1 | ←  ↰
      | 2 | |         ↓    |---|    ↑
      |---| |         |             |
        ↓   |         ↓             ↑
        ↓   |       |---|         |---|
      |---| |       | 4 | → --- → | 7 | 
      | 8 |-↑       |---|         |---|  
      |---|                         ↑
           \_______↘                |
                    ↘︎               ↑
      |---|         |---|         |---| 
      | 3 | → --- → | 6 | → --- → | 9 |
      |---|         |---|         |---|
        ↑ ------------------------- ↓
                     
"""

                
#------------------ Build the graph from the text files --------------------------------
def build_graph(path: str) -> dict:
    """
    Build adjacency list representation of the graph from a file
    Each line in the file has two integers: tail head --> representing edge tail --> head

    ═══════════════════════════════════════════════════════════════════════════
    VISUAL EXAMPLE: How this function processes the file
    ═══════════════════════════════════════════════════════════════════════════

    INPUT FILE (testcase1.txt):
    ┌─────────┐
    │  1 | 4  │  ← Edge from vertex 1 to vertex 4
    │  4 | 7  │  ← Edge from vertex 4 to vertex 7
    │  7 | 1  │  ← Edge from vertex 7 to vertex 1
    └─────────┘

    STEP 1: Read all integers into a list
    ────────────────────────────────────
    numbers = [1, 4, 4, 7, 7, 1]
               ↑  ↑  ↑  ↑  ↑  ↑
               pair1 pair2 pair3

    STEP 2: Process pairs to build adjacency list
    ────────────────────────────────────────────────

    Loop iteration 1: i=0
      tail = 1, head = 4
      graph_dictionary[1] = [4]  ← Create vertex 1, add edge to 4
      graph_dictionary[4] = []   ← Create vertex 4 (no edges yet)

      Visual: 1 → 4

    Loop iteration 2: i=2
      tail = 4, head = 7
      graph_dictionary[4] = [7]  ← Add edge from 4 to 7
      graph_dictionary[7] = []   ← Create vertex 7

      Visual: 1 → 4 → 7

    Loop iteration 3: i=4
      tail = 7, head = 1
      graph_dictionary[7] = [1]  ← Add edge from 7 to 1 (completes cycle!)

      Visual: 1 → 4 → 7 → 1 (cycle!)
              ↑___________↓

    FINAL RESULT (Adjacency List):
    ─────────────────────────────
    graph_dictionary = {
        1: [4],    ← Vertex 1 points to vertex 4
        4: [7],    ← Vertex 4 points to vertex 7
        7: [1]     ← Vertex 7 points to vertex 1
    }

    This represents the graph structure in memory
    ═══════════════════════════════════════════════════════════════════════════
    """
    # Read the integers from the file
    numbers = read_integers(path)
    # Create empty graph dictionary
    graph_dictionary = {}

    # Process pairs of numbers
    for i in range(0, len(numbers) - 1, 2):  # -1 to avoid incomplete pairs
        tail = numbers[i]
        head = numbers[i + 1]

        # Making sure the tail exists in the graph
        if tail not in graph_dictionary:
            graph_dictionary[tail] = []

        # Add edge: tail --> head
        graph_dictionary[tail].append(head)

        # Make sure head exists in graph
        if head not in graph_dictionary:
            graph_dictionary[head] = []

    return graph_dictionary

def depth_first_search_tracking_finish_times(vertex, graph, visited, finish_stack):
    """
    First Depth First Search to record and finish times.
    Add vertices to finish_stack in order of completion.

    ═══════════════════════════════════════════════════════════════════════════
    VISUAL EXAMPLE: Depth First Search - Tracking Finish Times
    ═══════════════════════════════════════════════════════════════════════════

    ┌─────────┐
    │  1 | 4  │  ← Edge from vertex 1 to vertex 4
    │  4 | 7  │  ← Edge from vertex 4 to vertex 7
    │  7 | 1  │  ← Edge from vertex 7 to vertex 1
    └─────────┘

    GRAPH STRUCTURE:
    ┌─────────────────┐
    │  1 → 4 → 7 → 1  │  (A cycle!)
    │  ↑___________↓  │
    └─────────────────┘

    graph = {1: [4], 4: [7], 7: [1]}

    RECURSIVE CALL TRACE (Starting from vertex 1):
    ─────────────────────────────────────────────────

    Call depth_first_search_tracking_finish_times(1):
      │ Mark 1 as visited → visited = {1}
      │ Check neighbors of 1: [4]
      │   └─→ 4 not visited, so recurse
      │
      └─→ Call depth_first_search_tracking_finish_times(4):
      |      │ Mark 4 as visited → visited = {1, 4}
      |      │ Check neighbors of 4: [7]
      |      │   └─→ 7 not visited, so recurse
      |      │
      |      └─→ Call depth_first_search_tracking_finish_times(7):
      |      |      │ Mark 7 as visited → visited = {1, 4, 7}
      |      |      │ Check neighbors of 7: [1]
      |      |      │   └─→ 1 already visited, SKIP (no recursion)
      |      |      │
      |      |      │ All neighbors explored!
      |      |      └─→ Add 7 to finish_stack
      |      |          finish_stack = [7] ✓ (7 finishes FIRST)
      |      |          Return to caller
      |      |
      |      │ Back to depth_first_search_tracking_finish_times(4):
      |      │ All neighbors explored!
      |      └─→ Add 4 to finish_stack
      |          finish_stack = [7, 4] ✓ (4 finishes SECOND)
      |          Return to caller
      |
      │ Back to depth_first_search_tracking_finish_times(1):
      │ All neighbors explored!
      └─→ Add 1 to finish_stack
          finish_stack = [7, 4, 1] ✓ (1 finishes LAST)
          Return

    FINISH ORDER (bottom to top):
    ──────────────────────────────
    finish_stack = [7, 4, 1]
                    ↑  ↑  ↑
                    1st 2nd 3rd (order of finishing)

    KEY INSIGHT: Vertices that finish LAST will be at the END of the stack.
                 When we pop() later, we get them in REVERSE finish order!

    ═══════════════════════════════════════════════════════════════════════════
    """

    # Mark current vertex as visited
    visited.add(vertex) # Prevents duplicates

    # Visit all unvisited neighbors recursively
    for neighbor in graph[vertex]: # Explore all neighbors
        if neighbor not in visited:
            depth_first_search_tracking_finish_times(neighbor, graph, visited, finish_stack)

    # After exploring all neighbors, record finish time
    finish_stack.append(vertex)
    
def fill_order(graph):
    """
    Performs Depth First Search on the graph and returns vertices ordered by the finish time
    Returns a stack where the top has the vertex with highest finish time

    ═══════════════════════════════════════════════════════════════════════════
    VISUAL EXAMPLE: fill_order - Ensuring ALL vertices are visited
    ═══════════════════════════════════════════════════════════════════════════

    PURPOSE: This wrapper function ensures we visit EVERY vertex, even if the
             graph has multiple disconnected components (separate "islands").

    EXAMPLE WITH DISCONNECTED COMPONENTS:
    ─────────────────────────────────────

    Graph with 2 separate cycles:
    ┌──────────────────────────────────┐
    │  Group 1: 1 → 4 → 7 → 1          │
    │           ↑___________↓          │
    │                                  │
    │  Group 2: 2 → 8 → 5 → 2          │  (Not connected to Group 1!)
    │           ↑___________↓          │
    └──────────────────────────────────┘

    graph = {1: [4], 4: [7], 7: [1], 2: [8], 8: [5], 5: [2]}

    EXECUTION STEP-BY-STEP:
    ───────────────────────

    visited = {}
    finish_stack = []

    Loop through all vertices: [1, 4, 7, 2, 8, 5]

    Iteration 1: vertex = 1
      │ 1 not in visited? YES
      └─→ Call depth_first_search_tracking_finish_times(1) → explores 1, 4, 7
          visited = {1, 4, 7}
          finish_stack = [7, 4, 1]

    Iteration 2: vertex = 4
      │ 4 not in visited? NO (already explored)
      └─→ SKIP

    Iteration 3: vertex = 7
      │ 7 not in visited? NO (already explored)
      └─→ SKIP

    Iteration 4: vertex = 2
      │ 2 not in visited? YES (new component!)
      └─→ Call depth_first_search_tracking_finish_times(2) → explores 2, 8, 5
          visited = {1, 4, 7, 2, 8, 5}
          finish_stack = [7, 4, 1, 5, 8, 2]

    Iteration 5: vertex = 8
      │ 8 not in visited? NO (already explored)
      └─→ SKIP

    Iteration 6: vertex = 5
      │ 5 not in visited? NO (already explored)
      └─→ SKIP

    FINAL RESULT:
    ─────────────
    finish_stack =   [7, 4, 1,  5, 8, 2]
                    └─Group1─┘ └─Group2─┘

    All vertices visited, even though they're in separate components!
    ═══════════════════════════════════════════════════════════════════════════
    """
    visited = set()
    finish_stack = []

    # Call Depth First Search for all unvisited vertices
    # Disconnected components = separate island 🏝️ with no edges to connect to them
    for vertex in graph: # tries every vertex
        if vertex not in visited:
            depth_first_search_tracking_finish_times(vertex, graph, visited, finish_stack)

    return finish_stack


def reverse_graph(graph):
    """
    Create the transpose (reverse) of the graph
    If original has edge u -> v, reversed has edge v -> u

    ═══════════════════════════════════════════════════════════════════════════
    VISUAL EXAMPLE: reverse_graph - Flipping ALL edges
    ═══════════════════════════════════════════════════════════════════════════

    PURPOSE: Reverse every edge direction to prepare for the second DFS.
             This is crucial for Kosaraju's algorithm!
             
    ORIGINAL GRAPH:
    ──────────────
    ┌─────────────────────┐
    │   1 ──→ 4 ──→ 7     │
    │   ↑           ↓     │
    │   └───────────┘     │
    └─────────────────────┘

    graph = {
        1: [4],    ← Vertex 1 has edge TO 4
        4: [7],    ← Vertex 4 has edge TO 7
        7: [1]     ← Vertex 7 has edge TO 1
    }

    STEP 1: Initialize empty reversed graph
    ────────────────────────────────────────
    reversed_graph = {
        1: [],     ← Vertex 1 exists (no edges yet)
        4: [],     ← Vertex 4 exists (no edges yet)
        7: []      ← Vertex 7 exists (no edges yet)
    }

    STEP 2: Flip each edge
    ───────────────────────

    Process vertex 1:
      │ Original: 1 → 4
      └─→ Reversed: 4 → 1
          reversed_graph[4].append(1)
          reversed_graph = {1: [], 4: [1], 7: []}

    Process vertex 4:
      │ Original: 4 → 7
      └─→ Reversed: 7 → 4
          reversed_graph[7].append(4)
          reversed_graph = {1: [], 4: [1], 7: [4]}

    Process vertex 7:
      │ Original: 7 → 1
      └─→ Reversed: 1 → 7
          reversed_graph[1].append(7)
          reversed_graph = {1: [7], 4: [1], 7: [4]}

    REVERSED GRAPH (Final):
    ───────────────────────
    ┌─────────────────────┐
    │   1 ←── 4 ←── 7     │
    │   ↓           ↑     │
    │   └───────────┘     │
    └─────────────────────┘

    reversed_graph = {
        1: [7],    ← Vertex 1 now has edge FROM 7
        4: [1],    ← Vertex 4 now has edge FROM 1
        7: [4]     ← Vertex 7 now has edge FROM 4
    }

    NOTICE: The cycle still exists, but arrows point the opposite way!
            Original: 1 → 4 → 7 → 1 (clockwise)
            Reversed: 1 ← 4 ← 7 ← 1 (counterclockwise)

    ═══════════════════════════════════════════════════════════════════════════
    """
    # Create an empty reverse graph
    reverse_graph = {}

    # Initialize all vertices in the reverse graph
    for vertex in graph:
        reverse_graph[vertex] = []

    # Flip all the edges: if original has u → v, reversed has v → u
    for vertex in graph:
        for neighbor in graph[vertex]:
            reverse_graph[neighbor].append(vertex)

    return reverse_graph
    

def depth_first_search_find_vertices(vertex, reverse_graph, visited):
    """
    Second Depth First Search to find Strongly Connected Components
    Returns the count of the vertices in the Strongly Connected Components

    ═══════════════════════════════════════════════════════════════════════════
    VISUAL EXAMPLE: Depth First Search - Counting Strongly Connected Components Size
    ═══════════════════════════════════════════════════════════════════════════

    PURPOSE: Starting from a vertex, explore all reachable vertices in the
             REVERSED graph and COUNT how many vertices are in this SCC.



    REVERSED GRAPH:
    ──────────────
    ┌─────────────────────┐
    │   1 ←── 4 ←── 7     │
    │   ↓           ↑     │
    │   └───────────┘     │
    └─────────────────────┘

    reversed_graph = {1: [7], 4: [1], 7: [4]}

    RECURSIVE CALL TRACE (Starting from vertex 1):
    ───────────────────────────────────────────────

    Call depth_first_search_find_vertices(1):
      │ Mark 1 as visited → visited = {1}
      │ count = 1 (counting vertex 1) current count is 1
      │ Check neighbors of 1 in REVERSED graph: [7]
      │   └─→ 7 not visited, so recurse...
      │
      └─→ Call depth_first_search_find_vertices(7):
      |      │ Mark 7 as visited → visited = {1, 7}
      |      │ count = 1 (counting vertex 7) current count is 2
      |      │ Check neighbors of 7: [4]
      |      │   └─→ 4 not visited, so recurse...
      |      │
      |      └─→ Call depth_first_search_find_vertices(4):
      |      |      │ Mark 4 as visited → visited = {1, 7, 4}
      |      |      │ count = 1 (counting vertex 4) current count is 3
      |      |      │ Check neighbors of 4: [1]
      |      |      │   └─→ 1 already visited, SKIP
      |      |      │
      |      |      │ All neighbors explored!
      |      |      └─→ return count = 1
      |      |                ↓
      |      |        count = 1 + 2 = 3 (1 from self + 2 from recursive call)
      |      |-----------------------------------------------------------------------------
      |      └─→ return count = 1
      |          ↓
      │        count = 1 + 1 = 2 (1 from self + 1 from recursive call)
      |------------------------------------------------------------------------------------
      └─→ return count = 3
              


    RESULT: This SCC has 3 vertices (1, 7, 4)
    ───────────────────────────────────────────

    COUNT ACCUMULATION:
      Vertex 4: returns 1
      Vertex 7: returns 1 + 1 = 2
      Vertex 1: returns 1 + 2 = 3 ✓

    KEY INSIGHT: The reversed edges "trap" the DFS inside the SCC!
                 We can't escape to other SCCs because those edges
                 now point the wrong direction.

    ═══════════════════════════════════════════════════════════════════════════
    """
    # Mark vertex as visited
    visited.add(vertex)
    # Start counting with 1 (this vertex)
    count = 1 # Count yourself here

    # Recursively visit all unvisited neighbors and add their counts
    for neighbor in reverse_graph[vertex]:
        if neighbor not in visited:
            count += depth_first_search_find_vertices(neighbor, reverse_graph, visited)

    return count

def find_strongly_connected_components(reverse_graph, finish_stack):
    """
    Find all Strongly Connected Components by doing Depth First Search
    on reversed graph in finish time order
    Returns a list of Strongly Connected Components sizes

    ═══════════════════════════════════════════════════════════════════════════
    VISUAL EXAMPLE: find_strongly_connected_components - The Final Step!
    ═══════════════════════════════════════════════════════════════════════════

    PURPOSE: Process vertices in finish time order (from depth_first_search_tracking_finish_times) and find each
             SCC by doing DFS on the reversed graph.

    INPUT DATA:
    ───────────
    finish_stack = [7, 4, 1]  (from fill_order)
                    ↑  ↑  ↑
                    finished first → finished last

    reversed_graph = {1: [7], 4: [1], 7: [4]}

    EXECUTION STEP-BY-STEP:
    ───────────────────────

    visited = {}
    scc_sizes = []

    ITERATION 1:
    ────────────
    Pop from stack → vertex = 1 (finished LAST in depth_first_search_tracking_finish_times)
    │
    ├─→ Is 1 visited? NO
    │   └─→ Call depth_first_search_find_vertices(1) on reversed graph
    │       Explores: 1 → 7 → 4 → 1 (trapped in cycle!)
    │       Returns: size = 3
    │       visited = {1, 7, 4}
    │
    └─→ Append 3 to scc_sizes
        scc_sizes = [3]

    ┌─────────────────────────────────────┐
    │ SCC #1 Found: {1, 4, 7} - Size: 3   │
    └─────────────────────────────────────┘

    ITERATION 2:
    ────────────
    Pop from stack → vertex = 4
    │
    └─→ Is 4 visited? YES (already counted in SCC #1)
        SKIP (don't double-count!)

    ITERATION 3:
    ────────────
    Pop from stack → vertex = 7
    │
    └─→ Is 7 visited? YES (already counted in SCC #1)
        SKIP

    Stack is empty, we're done!

    FINAL RESULT:
    ─────────────
    scc_sizes = [3]

    This means we found ONE strongly connected component with 3 vertices!

    ═══════════════════════════════════════════════════════════════════════════
    MORE COMPLEX EXAMPLE (Multiple SCCs):
    ═══════════════════════════════════════════════════════════════════════════

    If we had TWO separate cycles:

    finish_stack = [7, 4, 1, 5, 8, 2]

    Pop 2 → Find SCC: {2, 8, 5}, size = 3
            scc_sizes = [3]
            visited = {2, 8, 5}

    Pop 8 → Already visited, SKIP
    Pop 5 → Already visited, SKIP

    Pop 1 → Find SCC: {1, 4, 7}, size = 3
            scc_sizes = [3, 3]
            visited = {2, 8, 5, 1, 4, 7}

    Pop 4 → Already visited, SKIP
    Pop 7 → Already visited, SKIP

    Result: scc_sizes = [3, 3] (Two SCCs, each with 3 vertices!)

    ═══════════════════════════════════════════════════════════════════════════
    """
    # Create a new visited set (fresh start for depth_first_search_find_vertices)
    visited = set()
    strongly_connected_components_sizes = []

    # Process vertices from finish_stack in reverse order (highest finish time first)
    while finish_stack:
        vertex = finish_stack.pop()  # Gets the vertex with the highest finish time

        # If vertex not visited yet, it's a new strongly connected component
        if vertex not in visited:
            size = depth_first_search_find_vertices(vertex, reverse_graph, visited)
            strongly_connected_components_sizes.append(size)

    return strongly_connected_components_sizes
    

def process_file(path):
    """
    Process one graph file and return the top 5 Strongly Connected Components sizes

    ═══════════════════════════════════════════════════════════════════════════
    VISUAL EXAMPLE: process_file - KOSARAJU'S ALGORITHM COMPLETE FLOW
    ═══════════════════════════════════════════════════════════════════════════

    This function orchestrates the entire Kosaraju's Algorithm!

    INPUT: testcase1.txt
    ──────────────────────

    FILE CONTENTS:
    ┌─────────┐
    │  1 | 4  │  ← Edge from vertex 1 to vertex 4
    │  4 | 7  │  ← Edge from vertex 4 to vertex 7
    │  7 | 1  │  ← Edge from vertex 7 to vertex 1
    └─────────┘

    ═══════════════════════════════════════════════════════════════════════════
    STEP 1: Build the Graph (Adjacency List)
    ═══════════════════════════════════════════════════════════════════════════

    graph = build_graph("testcase1.txt")

    Result:
    ┌─────────────────────┐
    │   1 ──→ 4 ──→ 7     │
    │   ↑           ↓     │
    │   └───────────┘     │
    └─────────────────────┘

    graph = {1: [4], 4: [7], 7: [1]}

    ═══════════════════════════════════════════════════════════════════════════
    STEP 2: First Depth First Search - Get Finish Times
    ═══════════════════════════════════════════════════════════════════════════

    finish_stack = fill_order(graph)

    DFS explores: 1 → 4 → 7
    Finish order: 7 (first), 4 (second), 1 (last)

    Result:
    finish_stack = [7, 4, 1]
                    ↑      ↑
                    first  last to finish

    ═══════════════════════════════════════════════════════════════════════════
    STEP 3: Reverse the Graph
    ═══════════════════════════════════════════════════════════════════════════

    reversed_graph = reverse_graph(graph)

    All arrows flipped!
    ┌─────────────────────┐
    │   1 ←── 4 ←── 7     │
    │   ↓           ↑     │
    │   └───────────┘     │
    └─────────────────────┘

    reversed_graph = {1: [7], 4: [1], 7: [4]}

    ═══════════════════════════════════════════════════════════════════════════
    STEP 4: Second Depth First Search - Find Strongly Connected Components
    ═══════════════════════════════════════════════════════════════════════════

    scc_sizes = find_strongly_connected_components(reversed_graph, finish_stack)

    Process in finish time order (pop from stack):
      1. Start at vertex 1 → Explores entire SCC {1, 7, 4} → Size: 3
      2. Vertex 4 already visited → Skip
      3. Vertex 7 already visited → Skip

    Result:
    scc_sizes = [3]  (One SCC with 3 vertices)

    ═══════════════════════════════════════════════════════════════════════════
    STEP 5: Sort Sizes (Largest First)
    ═══════════════════════════════════════════════════════════════════════════

    scc_sizes.sort(reverse=True)

    Result:
    scc_sizes = [3]  (Already in order - only one SCC)

    ═══════════════════════════════════════════════════════════════════════════
    STEP 6: Get Top 5, Pad with Zeros
    ═══════════════════════════════════════════════════════════════════════════

    top_five = [3]
    Pad to length 5: [3, 0, 0, 0, 0]

    Wait! We actually have 3 SCCs of size 3 each in testcase1!
    For the real testcase1, result would be: [3, 3, 3, 0, 0]

    ═══════════════════════════════════════════════════════════════════════════
    FINAL OUTPUT: [3, 3, 3, 0, 0]
    ═══════════════════════════════════════════════════════════════════════════

    This represents the top 5 largest Strongly Connected Components:
    - 1st largest SCC: 3 vertices
    - 2nd largest SCC: 3 vertices
    - 3rd largest SCC: 3 vertices
    - 4th largest SCC: 0 (doesn't exist)
    - 5th largest SCC: 0 (doesn't exist)

    ═══════════════════════════════════════════════════════════════════════════
    """
    # Step 1: Build the graph from file
    graph = build_graph(path)

    # Step 2: First DFS to get finish times
    finish_stack = fill_order(graph)

    # Step 3: Reverse the graph (flip all edges)
    reversed_graph = reverse_graph(graph)

    # Step 4: Second DFS to find the strongly connected components
    strongly_connected_components_sizes = find_strongly_connected_components(reversed_graph, finish_stack)

    # Step 5: Sort sizes in descending order (largest first)
    strongly_connected_components_sizes.sort(reverse=True)

    # Step 6: Get top 5, pad with zeros if needed
    top_five = strongly_connected_components_sizes[:5]  # Get first five elements
    while len(top_five) < 5:
        top_five.append(0)  # Pad with zeros if less than five

    return top_five

""" 
Time Complexity: O(V + E) --> O(n)
Space Complexity: O(V + E)

Real life Uses
- Social Networks
    - Friend Groups
    - Follow Other People
- Navigation and Maps
    - One-Way Streets in a City
- Website Link Structure
    - Apple and Google Ranks websites
- Biology
    - Ecosystems Analysis

"""

def main(argv: Iterable[str]) -> None:
        args = list(argv)
        
        if len(args) == 0:
            args = ["testcase1.txt", 
                    "testcase2.txt", 
                    "testcase3.txt", 
                    "testcase4.txt",
                    "testcase5.txt",
                    "challengeset.txt"]
        for path in args:
            start_time = time.time()
            top_five = process_file(path)
            end_time = time.time()
            elapsed_time = end_time - start_time
            
            output = ",".join(str(size) for size in top_five)
            print("="*40)
            print(f"{path}: {output}")
            print(f"Time taken: {elapsed_time:.2f} seconds")    

if __name__ == "__main__":
    main(sys.argv[1:])