class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        """
        generate a graph from prerequisites and check for cycle.

        T: O(V+E)
        S: O(V+E)
        """
        graph = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            graph[crs].append(pre)

        visited_path = set()
        visited_ever = set()

        def dfs_cycle(node):
            if node in visited_ever:
                return False

            visited_path.add(node)
            
            for v in graph[node]:
                if v in visited_path:
                    return True
                else:
                    if dfs_cycle(v):
                        return True
            
            visited_path.remove(node)
            visited_ever.add(node)
            return False
        
        for node in graph.keys():
            if dfs_cycle(node):
                return False
            # visited_ever.add(node)
        return True