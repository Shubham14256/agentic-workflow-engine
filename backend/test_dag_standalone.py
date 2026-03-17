"""
Standalone Test Suite for DAG Validation Algorithm
No dependencies required - pure Python
"""

from typing import List, Dict


class Edge:
    def __init__(self, source: str, target: str):
        self.source = source
        self.target = target


def is_dag(nodes: List[str], edges: List[Edge]) -> bool:
    """
    Detect if graph is a Directed Acyclic Graph using DFS.
    
    Algorithm:
    - WHITE (0): Unvisited node
    - GRAY (1): Currently in DFS stack (visiting)
    - BLACK (2): Fully processed
    
    If we encounter a GRAY node during DFS, we have a cycle.
    
    Time Complexity: O(V + E)
    Space Complexity: O(V)
    """
    # Build adjacency list
    graph: Dict[str, List[str]] = {node: [] for node in nodes}
    for edge in edges:
        if edge.source in graph:
            graph[edge.source].append(edge.target)
    
    # Color states: 0=WHITE, 1=GRAY, 2=BLACK
    color: Dict[str, int] = {node: 0 for node in nodes}
    
    def dfs(node: str) -> bool:
        """Returns True if cycle detected, False otherwise"""
        if color[node] == 1:  # GRAY - back edge found (cycle!)
            return True
        if color[node] == 2:  # BLACK - already processed
            return False
        
        color[node] = 1  # Mark as GRAY (visiting)
        
        # Visit all neighbors
        for neighbor in graph.get(node, []):
            if neighbor in color and dfs(neighbor):
                return True
        
        color[node] = 2  # Mark as BLACK (done)
        return False
    
    # Check all nodes (handles disconnected components)
    for node in nodes:
        if color[node] == 0:  # Unvisited
            if dfs(node):
                return False  # Cycle detected
    
    return True  # No cycles - valid DAG


# Test Suite
def test_empty_graph():
    nodes = []
    edges = []
    assert is_dag(nodes, edges) == True
    print("✅ Test 1: Empty graph")


def test_single_node():
    nodes = ["A"]
    edges = []
    assert is_dag(nodes, edges) == True
    print("✅ Test 2: Single node")


def test_simple_chain():
    nodes = ["A", "B", "C"]
    edges = [Edge("A", "B"), Edge("B", "C")]
    assert is_dag(nodes, edges) == True
    print("✅ Test 3: Simple chain (A → B → C)")


def test_simple_cycle():
    nodes = ["A", "B", "C"]
    edges = [Edge("A", "B"), Edge("B", "C"), Edge("C", "A")]
    assert is_dag(nodes, edges) == False
    print("✅ Test 4: Simple cycle (A → B → C → A)")


def test_self_loop():
    nodes = ["A"]
    edges = [Edge("A", "A")]
    assert is_dag(nodes, edges) == False
    print("✅ Test 5: Self-loop (A → A)")


def test_diamond_pattern():
    nodes = ["A", "B", "C", "D"]
    edges = [
        Edge("A", "B"),
        Edge("A", "C"),
        Edge("B", "D"),
        Edge("C", "D"),
    ]
    assert is_dag(nodes, edges) == True
    print("✅ Test 6: Diamond pattern")


def test_disconnected_components():
    nodes = ["A", "B", "C", "D"]
    edges = [Edge("A", "B"), Edge("C", "D")]
    assert is_dag(nodes, edges) == True
    print("✅ Test 7: Disconnected components")


def test_complex_dag():
    nodes = ["Input1", "Input2", "LLM", "Text", "Output"]
    edges = [
        Edge("Input1", "LLM"),
        Edge("Input2", "LLM"),
        Edge("LLM", "Text"),
        Edge("Text", "Output"),
    ]
    assert is_dag(nodes, edges) == True
    print("✅ Test 8: Complex DAG (VectorShift pipeline)")


def test_cycle_in_middle():
    nodes = ["A", "B", "C", "D", "E"]
    edges = [
        Edge("A", "B"),
        Edge("B", "C"),
        Edge("C", "D"),
        Edge("D", "B"),  # Cycle: B → C → D → B
        Edge("D", "E"),
    ]
    assert is_dag(nodes, edges) == False
    print("✅ Test 9: Cycle in middle")


def test_multiple_cycles():
    nodes = ["A", "B", "C", "D"]
    edges = [
        Edge("A", "B"),
        Edge("B", "A"),  # Cycle 1
        Edge("C", "D"),
        Edge("D", "C"),  # Cycle 2
    ]
    assert is_dag(nodes, edges) == False
    print("✅ Test 10: Multiple cycles")


def test_isolated_nodes():
    nodes = ["A", "B", "C", "D", "E"]
    edges = [Edge("A", "B")]
    assert is_dag(nodes, edges) == True
    print("✅ Test 11: Isolated nodes")


def test_large_dag():
    nodes = [f"node_{i}" for i in range(100)]
    edges = [Edge(f"node_{i}", f"node_{i+1}") for i in range(99)]
    assert is_dag(nodes, edges) == True
    print("✅ Test 12: Large DAG (100 nodes)")


def test_large_cycle():
    nodes = [f"node_{i}" for i in range(100)]
    edges = [Edge(f"node_{i}", f"node_{i+1}") for i in range(99)]
    edges.append(Edge("node_99", "node_0"))
    assert is_dag(nodes, edges) == False
    print("✅ Test 13: Large cycle (100 nodes)")


def test_tree_structure():
    nodes = ["root", "left", "right", "ll", "lr", "rl", "rr"]
    edges = [
        Edge("root", "left"),
        Edge("root", "right"),
        Edge("left", "ll"),
        Edge("left", "lr"),
        Edge("right", "rl"),
        Edge("right", "rr"),
    ]
    assert is_dag(nodes, edges) == True
    print("✅ Test 14: Tree structure")


def test_converging_paths():
    nodes = ["A", "B", "C", "D", "E", "F"]
    edges = [
        Edge("A", "D"),
        Edge("B", "D"),
        Edge("C", "D"),
        Edge("D", "E"),
        Edge("E", "F"),
    ]
    assert is_dag(nodes, edges) == True
    print("✅ Test 15: Converging paths")


if __name__ == "__main__":
    print("\n🧪 DAG Algorithm Test Suite (Standalone)\n")
    print("=" * 60)
    
    test_empty_graph()
    test_single_node()
    test_simple_chain()
    test_simple_cycle()
    test_self_loop()
    test_diamond_pattern()
    test_disconnected_components()
    test_complex_dag()
    test_cycle_in_middle()
    test_multiple_cycles()
    test_isolated_nodes()
    test_large_dag()
    test_large_cycle()
    test_tree_structure()
    test_converging_paths()
    
    print("=" * 60)
    print("\n✅ All 15 tests passed! Algorithm verified.")
    print("📊 Complexity: O(V + E) - Optimal")
    print("🎯 Edge cases covered: Empty, Single, Cycles, Disconnected")
    print("🚀 Production ready!\n")
