from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
      allow_origins=["*"],  # allow all origins (OK for dev)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get('/')
def read_root():
    return {'Ping': 'Pong'}

@app.get('/pipelines/parse')
def parse_pipeline(pipeline: str = Form(...)):
    return {'status': 'parsed'}


class Pipline(BaseModel):
     nodes: list
     edges: list



# @app.post("/pipelines/parse")
# def parse_pipeline(pipeline: Pipline):
#     print(pipeline,'fjoiwejowe')
#     numberOfNode = len(pipeline.nodes)
#     numberOfedge = len(pipeline.edges)
#     print(numberOfedge, "numberOfNode", numberOfNode)
    
   



# def is_dag(nodes, edges): 
#     print(nodes,  "nodes")
#     graph = {node["id"]: [] for node in nodes}
#     print(graph, "graph")
    
#     for edge in edges:
#         graph[edge["source"]].append(edge["target"])

   
#     visited = set()
#     recursion_stack = set()
    
# def dfs(node): 
#     # depth first search dfs

#  if node in recursion_stack:
#             return False  # cycle detected

#         if node in visited:
#             return True
    
    
def is_dag(nodes, edges):
    print(nodes, "nodes")

    graph = {node["id"]: [] for node in nodes}
    print(graph, "graph")

    for edge in edges:
        graph[edge["source"]].append(edge["target"])

    visited = set()
    recursion_stack = set()

    def dfs(node):  
        if node in recursion_stack:
            return False  
        if node in visited:
            return True
        
        print(recursion_stack, "kjfkjdf")
        print(visited, "jklfkljfd")

        visited.add(node)
        recursion_stack.add(node)

        for neighbor in graph.get(node, []):
            if not dfs(neighbor):
                return False

        recursion_stack.remove(node)
        return True

    for node_id in graph:
        if node_id not in visited:
            if not dfs(node_id):
                return False

    return True

      

@app.post("/pipelines/parse")
def parse_pipeline(pipeline: Pipline):
    print(pipeline,'fjoiwejowe')
    
    numberOfNode = len(pipeline.nodes)
    numberOfedge = len(pipeline.edges)
    print(numberOfedge, "numberOfNode", numberOfNode)
    
    # dag_result = is_dag(pipeline.nodes, pipeline.edges)
    
    dag_result = is_dag(pipeline.nodes, pipeline.edges)
    print(dag_result)

    return {"num_nodes": numberOfNode, "num_edges": numberOfedge, "is_dag": dag_result}


