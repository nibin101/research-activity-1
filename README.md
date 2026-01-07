# Associohedron and Binary Tree Rotation Analysis

This project implements algorithms for generating binary trees, performing tree rotations, visualizing associohedron graphs, and computing rotation distances between binary trees.

## Overview

An **associohedron** is a polytope whose vertices represent all valid binary trees with a given number of nodes, and whose edges represent tree rotations. This project provides tools to:

- Generate all binary trees with n nodes (Catalan number enumeration)
- Perform left and right rotations on binary trees
- Visualize associohedron graphs using NetworkX and Matplotlib
- Calculate rotation distances between trees using BFS
- Compute distance matrices for all pairs of trees
- Benchmark time and space complexity

## Dependencies

### Required Python Packages

Install all dependencies at once using the requirements file:

```bash
pip install -r requirements.txt
```

Or install individually:

```bash
pip install networkx matplotlib psutil
```

- **networkx**: For graph creation and manipulation
- **matplotlib**: For visualization of graphs and trees
- **psutil**: For memory profiling in benchmarks

### Python Version

- Python 3.6 or higher

## Project Structure

```
.
├── 1_generate_trees.py              # Generate all binary trees with n nodes
├── 2_rotations.py                   # Interactive tree rotation operations
├── 3_associohedron_edges.py         # Find all edges in the associohedron graph
├── 4_associohedron_using_matplotlib.py  # Visualize associohedron graph
├── 5_rotation_distance.py           # Calculate rotation distance between two trees
├── 6_distance_matrix.py             # Compute distance matrix for all tree pairs
├── benchmark.py                     # Performance benchmarking tool
└── time and space complexity/       # Benchmark results directory
```

## How to Run

### 1. Generate All Binary Trees

Generates and prints all possible binary trees with n nodes.

```bash
python 1_generate_trees.py
```

**Description**: This script generates all Catalan trees for n=5 nodes. You can modify the value of `n` in the script to generate trees for different sizes.

**Output**: Prints all trees in nested parenthesis notation, e.g., `((.,.a,.),a,(.,a,.))`

---

### 2. Interactive Tree Rotations

Interactively perform rotations on a binary tree.

```bash
python 2_rotations.py
```

**How to use**:
1. The program starts with a left-skewed tree
2. It displays the current tree structure
3. You're prompted to choose a rotation type (left=1, right=2)
4. Enter node position to rotate
5. Continue until satisfied

**Example Session**:
```
Current tree: (((((.,5,.),4,.),3,.),2,.),1,.)
Allowed rotations: [2]
Enter your choice (1 for left, 2 for right): 2
Enter the node position: 5
```

---

### 3. Find Associohedron Edges

Generates all edges of the associohedron graph for n nodes.

```bash
python 3_associohedron_edges.py
```

**Input**: Enter the number of nodes when prompted

**Output**: Displays all edges (tree pairs connected by a single rotation) and the total edge count

**Example**:
```
Enter the number of nodes: 4
Edge 1: (((.,1,.),2,.),3,.) <-> ((.,1,.),2,(.,3,.))
...
Total edges: 14
```

---

### 4. Visualize Associohedron Graph

Creates a visual representation of the associohedron using Matplotlib.

```bash
python 4_associohedron_using_matplotlib.py
```

**Input**: Enter the number of nodes when prompted (recommended: n ≤ 5 for clarity)

**Output**: 
- Displays an interactive graph window
- Each node represents a binary tree
- Edges represent single rotation transformations
- Graph is saved as `associohedron_n{n}.png`

**Controls**:
- Zoom in/out with mouse wheel
- Pan by clicking and dragging
- Close window to end

---

### 5. Calculate Rotation Distance

Computes the minimum rotation distance between two specific trees.

```bash
python 5_rotation_distance.py
```

**Input**: 
1. Enter number of nodes
2. Enter source tree (in parenthesis notation)
3. Enter target tree (in parenthesis notation)

**Output**: 
- Shortest distance
- Visual graph showing the path

**Example**:
```
Enter the number of nodes: 4
Enter source tree: (((.,1,.),2,.),3,.)
Enter target tree: (.,1,(.,2,(.,3,.)))
Shortest distance: 5
```

---

### 6. Compute Distance Matrix

Generates a complete distance matrix for all pairs of trees.

```bash
python 6_distance_matrix.py
```

**Input**: Enter the number of nodes (Warning: n > 6 may take considerable time)

**Output**: 
- Displays distance matrix as a table
- Saves visualization as `distance_matrix_n{n}.png`
- Shows statistics (max distance, average distance)

**Matrix Format**:
```
     T1  T2  T3  T4  T5
T1 [  0   1   2   3   4]
T2 [  1   0   1   2   3]
...
```

---

### 7. Performance Benchmarking

Measures time and memory usage for the distance matrix computation.

```bash
python benchmark.py
```

**Input**: 
1. Enter maximum n value (recommended: ≤ 6)
2. Enter CSV filename to save results

**Output**: CSV file with columns:
- `n`: Number of nodes
- `number_of_trees`: Catalan(n)
- `peak_memory_MB`: Peak memory usage

**Example**:
```
Enter max n (≤6): 5
Enter CSV filename: benchmark_results.csv
```

**Result CSV**:
```
n,number_of_trees,peak_memory_MB
2,2,15.23
3,5,16.45
4,14,18.67
5,42,25.89
```

---

## Important Notes

### Complexity Considerations

- **Number of trees**: Grows as Catalan(n) = (2n)! / ((n+1)! * n!)
  - n=3: 5 trees
  - n=4: 14 trees
  - n=5: 42 trees
  - n=6: 132 trees
  - n=7: 429 trees

- **Distance Matrix**: O(Catalan(n)²) space and time
- For n > 6, consider using smaller subsets or optimized algorithms

### Tree Notation

Trees are represented using nested parentheses:
- `.` represents an empty subtree
- `a` or numbers (1,2,3...) represent node values
- Format: `(left_subtree, value, right_subtree)`

**Examples**:
- Right-skewed tree (n=3): `(.,1,(.,2,(.,3,.)))`
- Left-skewed tree (n=3): `(((.,3,.),2,.),1,.)`
- Balanced tree (n=3): `((.,3,.),2,(.,1,.))`

### Rotation Operations

- **Left Rotation**: Rotates a node with its right child
- **Right Rotation**: Rotates a node with its left child
- Only nodes with the respective child can perform the rotation

---

## Visualization Features

### Associohedron Graph
- Nodes: Binary trees
- Edges: Single rotation transforms
- Layout: Spring layout for visual clarity
- Colors: Can be customized in the code

### Distance Matrix Heatmap
- Color intensity indicates distance
- Darker colors = greater distance
- Includes color bar for reference

---

## Use Cases

1. **Educational**: Understanding tree rotations and graph theory
2. **Research**: Analyzing properties of associohedron polytopes
3. **Algorithm Analysis**: Studying rotation distance algorithms
4. **Performance Testing**: Benchmarking on different tree sizes

---

## Troubleshooting

### Memory Issues
If you encounter memory errors with large n:
- Reduce n value
- Close other applications
- Use benchmark.py to estimate memory requirements first

### Visualization Issues
If graphs don't display properly:
- Ensure you have a display environment (not SSH without X forwarding)
- For n > 5, visualization may be cluttered; consider reducing n
- Update matplotlib: `pip install --upgrade matplotlib`

### Performance Tips
- For n ≥ 6, use distance matrix computation sparingly
- Benchmark first to estimate runtime
- Consider implementing memoization for repeated computations

---

## Authors

Nibin Thomas

## License

This project is for educational and research purposes.

---

## References

- Catalan Numbers and Binary Trees
- Tree Rotation Algorithms
- Associohedron Polytopes
- Graph Theory and NetworkX Documentation
