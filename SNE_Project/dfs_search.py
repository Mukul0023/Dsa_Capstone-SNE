def dfs_depth(graph, start, depth, visited=None):

    if visited is None:
        visited = set()

    if depth < 0:
        return visited

    visited.add(start)

    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs_depth(graph, neighbor, depth - 1, visited)

    return visited