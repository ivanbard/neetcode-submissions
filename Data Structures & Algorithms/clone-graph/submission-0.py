"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
        
        # hash map of already cloned nodes
        visited = {}

        def dfs(x):
            if x in visited:
                # return clone
                return visited[x]
            else:
                clone = Node(x.val, None)
                visited[x] = clone

                if x.neighbors != []:
                    for i in range(len(x.neighbors)):
                        visited[x].neighbors.append(dfs(x.neighbors[i]))

            return visited[x]


        return dfs(node)