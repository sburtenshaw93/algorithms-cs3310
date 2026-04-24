# Project 4 Computing Strongly Connected Components
Understanding G = (V, E) - Graph Notation
G = the entire graph
V = Vertices (the nodes/points in the graph)
E = Edges (the connections between nodes)
G = (V, E) - Graph equals Vertices and Edges.

Each line represents a directed edge (an arrow from one vertex to another)
- 1 4 means: there's an edge FROM vertex 1 TO vertex 4 (written as 1→4)
- 2 8 means: there's an edge FROM vertex 2 TO vertex 8 (written as 2→8)

Breaking Down Testcase 1
Map out the complete graph structure: Vertices (V): {1, 2, 3, 4, 5, 6, 7, 8, 9} Edges (E):
- 1 → 4
- 2 → 8
- 3 → 6
- 4 → 7
- 5 → 2
- 6 → 9
- 7 → 1
- 8 → 5
- 8 → 6 (vertex 8 has TWO outgoing edges!)
- 9 → 7
- 9 → 3 (vertex 9 also has TWO outgoing edges!)

![alt text](image.png)


### Test case #1: A 9-vertex 11-edge graph. Top 5 SCC sizes: 3,3,3,0,0

### Test case #2: An 8-vertex 14-edge graph. Top 5 SCC sizes: 3,3,2,0,0

### Test case #3: An 8-vertex 9-edge graph. Top 5 SCC sizes: 3,3,1,1,0

### Test case #4: An 8-vertex 11-edge graph. Top 5 SCC sizes: 7,1,0,0,0

### Test case #5: A 12-vertex 20-edge graph. Top 5 SCC sizes: 6,3,2,1,0

### Challenge data set: This file describes the edges of a directed graph. Vertices are labeled as positive integers from 1 to 875714. Each row indicates one edge of the graph (the tail and head vertices, in that order). For example, the eleventh row ("2 13019") indicates that there is an edge directed from vertex 2 to vertex 13019. What are the sizes of the biggest five strongly connected components?