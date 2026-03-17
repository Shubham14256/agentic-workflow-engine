"""
Test Suite for DAG Validation Algorithm
Comprehensive edge case coverage
"""

from main import is_dag, Edge


def test_empty_graph():
    """Empty graph is a valid DAG"""
    nodes = []
    edges = []
    assert is_dag(nodes, edges) == True
    print("✅ Test 1: Empty graph")


def test_single_node():
    """Single node with no edges is a valid DAG"""
    nodes = ["A"]
    edges = []
    assert is_dag(nodes, edges) == True
    print("✅ Test 2: Single node")


def test_simple_chain():
    """A → B → C is a valid DAG"""
    nodes = ["A", "B", "C"]
    edges = [
        Edge(source="A", target="B"),
        Edge(source="B", target="C"),
    ]
    assert is_dag(nodes, edges) == True
    print("✅ Test 3: Simple chain")


def test_simple_cycle():
    """A → B → C → A contains a cycle"""
    nodes = ["A", "B", "C"]
    edges = [
        Edge(source="A", target="B"),
        Edge(source="B", target="C"),
        Edge(source="C", target="A"),
    ]
    assert is_dag(nodes, edges) == False
    print("✅ Test 4: Simple cycle")


def test_self_loop():
    """A → A is a cycle"""
    nodes = ["A"]
    edges = [Edge(source="A", target="A")]
    assert is_dag(nodes, edges) == False
    print("✅ Test 5: Self-loop")


def test_diamond_pattern():
    """Diamond pattern is a valid DAG"""
    nodes = ["A", "B", "C", "D"]
    edges = [
        Edge(source="A", target="B"),
        Edge(source="A", target="C"),
        Edge(source="B", target="D"),
        Edge(source="C", target="D"),
    ]
    assert is_dag(nodes, edges) == True
    print("✅ Test 6: Diamond pattern")


def test_disconnected_components():
    """A → B and C → D (disconnected) is a valid DAG"""
    nodes = ["A", "B", "C", "D"]
    edges = [
        Edge(source="A", target="B"),
        Edge(source="C", target="D"),
    ]
    assert is_dag(nodes, edges) == True
    print("✅ Test 7: Disconnected components")


def test_complex_dag():
    """Complex multi-path DAG"""
    nodes = ["Input1", "Input2", "LLM", "Text", "Output"]
    edges = [
        Edge(source="Input1", target="LLM"),
        Edge(source="Input2", target="LLM"),
        Edge(source="LLM", target="Text"),
        Edge(source="Text", target="Output"),
    ]
    assert is_dag(nodes, edges) == True
    print("✅ Test 8: Complex DAG")


def test_cycle_in_middle():
    """Cycle in the middle of graph"""
    nodes = ["A", "B", "C", "D", "E"]
    edges = [
        Edge(source="A", target="B"),
        Edge(source="B", target="C"),
        Edge(source="C", target="D"),
        Edge(source="D", target="B"),  # Cycle: B → C → D → B
        Edge(source="D", target="E"),
    ]
    assert is_dag(nodes, edges) == False
    print("✅ Test 9: Cycle in middle")


def test_multiple_cycles():
    """Multiple cycles in graph"""
    nodes = ["A", "B", "C", "D"]
    edges = [
        Edge(source="A", target="B"),
        Edge(source="B", target="A"),  # Cycle 1
        Edge(source="C", target="D"),
        Edge(source="D", target="C"),  # Cycle 2
    ]
    assert is_dag(nodes, edges) == False
    print("✅ Test 10: Multiple cycles")


def test_isolated_nodes():
    """Isolated nodes with some connections"""
    nodes = ["A", "B", "C", "D", "E"]
    edges = [
        Edge(source="A", target="B"),
        # C, D, E are isolated
    ]
    assert is_dag(nodes, edges) == True
    print("✅ Test 11: Isolated nodes")


def test_large_dag():
    """Large DAG with 100 nodes"""
    nodes = [f"node_{i}" for i in range(100)]
    edges = [Edge(source=f"node_{i}", target=f"node_{i+1}") for i in range(99)]
    assert is_dag(nodes, edges) == True
    print("✅ Test 12: Large DAG (100 nodes)")


def test_large_cycle():
    """Large cycle with 100 nodes"""
    nodes = [f"node_{i}" for i in range(100)]
    edges = [Edge(source=f"node_{i}", target=f"node_{i+1}") for i in range(99)]
    edges.append(Edge(source="node_99", target="node_0"))  # Close the cycle
    assert is_dag(nodes, edges) == False
    print("✅ Test 13: Large cycle (100 nodes)")


def test_tree_structure():
    """Binary tree is a valid DAG"""
    nodes = ["root", "left", "right", "ll", "lr", "rl", "rr"]
    edges = [
        Edge(source="root", target="left"),
        Edge(source="root", target="right"),
        Edge(source="left", target="ll"),
        Edge(source="left", target="lr"),
        Edge(source="right", target="rl"),
        Edge(source="right", target="rr"),
    ]
    assert is_dag(nodes, edges) == True
    print("✅ Test 14: Tree structure")


def test_converging_paths():
    """Multiple paths converging to single node"""
    nodes = ["A", "B", "C", "D", "E", "F"]
    edges = [
        Edge(source="A", target="D"),
        Edge(source="B", target="D"),
        Edge(source="C", target="D"),
        Edge(source="D", target="E"),
        Edge(source="E", target="F"),
    ]
    assert is_dag(nodes, edges) == True
    print("✅ Test 15: Converging paths")


if __name__ == "__main__":
    print("\n🧪 Running DAG Algorithm Test Suite\n")
    print("=" * 50)
    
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
    
    print("=" * 50)
    print("\n✅ All 15 tests passed! Algorithm verified.\n")
