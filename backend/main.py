"""
 DAG Validation with DFS Cycle Detection
Algorithmic Integrity: O(V+E) complexity, pure Python implementation
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Set

app = FastAPI(title="VectorShift Pipeline API", version="1.0.0")

# CORS Configuration for React Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request/Response Models
class Edge(BaseModel):
    source: str
    target: str


class PipelinePayload(BaseModel):
    nodes: List[str]
    edges: List[Edge]


class PipelineResponse(BaseModel):
    num_nodes: int
    num_edges: int
    is_dag: bool


# Core Algorithm: DFS-based Cycle Detection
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


@app.get('/')
def read_root():
    """Health check endpoint"""
    return {'status': 'online', 'service': 'VectorShift Pipeline API'}


@app.post('/pipelines/parse', response_model=PipelineResponse)
def parse_pipeline(payload: PipelinePayload):
    """
    Validate pipeline and detect if it's a valid DAG.
    
    Contract:
    - Input: { nodes: [str], edges: [{ source: str, target: str }] }
    - Output: { num_nodes: int, num_edges: int, is_dag: bool }
    """
    try:
        num_nodes = len(payload.nodes)
        num_edges = len(payload.edges)
        
        # Edge case: Empty graph is a valid DAG
        if num_nodes == 0:
            return PipelineResponse(
                num_nodes=0,
                num_edges=0,
                is_dag=True
            )
        
        # Run DFS cycle detection
        dag_status = is_dag(payload.nodes, payload.edges)
        
        return PipelineResponse(
            num_nodes=num_nodes,
            num_edges=num_edges,
            is_dag=dag_status
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Pipeline validation failed: {str(e)}"
        )


# Additional utility endpoint for debugging
@app.post('/pipelines/validate')
def validate_pipeline_detailed(payload: PipelinePayload):
    """Extended validation with detailed graph analysis"""
    num_nodes = len(payload.nodes)
    num_edges = len(payload.edges)
    dag_status = is_dag(payload.nodes, payload.edges)
    
    # Calculate additional metrics
    node_set = set(payload.nodes)
    edge_nodes = set()
    for edge in payload.edges:
        edge_nodes.add(edge.source)
        edge_nodes.add(edge.target)
    
    isolated_nodes = node_set - edge_nodes
    
    return {
        "num_nodes": num_nodes,
        "num_edges": num_edges,
        "is_dag": dag_status,
        "isolated_nodes": len(isolated_nodes),
        "connected_nodes": len(edge_nodes),
        "graph_density": round(num_edges / (num_nodes * (num_nodes - 1)) if num_nodes > 1 else 0, 3)
    }
