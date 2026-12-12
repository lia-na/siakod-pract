from algorithms.simple_queue import Queue


def dfs_intervals(root, get_children, size):
    tin = [-1] * size
    tout = [-1] * size
    timer = 0

    def dfs(node):
        nonlocal timer

        tin[node] = timer
        timer += 1

        for child in get_children(node):
            dfs(child)

        tout[node] = timer
        timer += 1

    dfs(root)
    return tin, tout



def is_nested(node, ancestor, tin, tout):
    return tin[ancestor] <= tin[node] and tout[node] <= tout[ancestor]


def bfs_path(start, get_neighbors, is_target, size):
    queue = Queue()
    visited = [False] * size
    parent = [-1] * size

    queue.push(start)
    visited[start] = True

    while not queue.is_empty():
        node = queue.pop()

        if is_target(node):
            path = []

            while node != -1:
                path.append(node)
                node = parent[node]

            return path[::-1]

        for neighbor in get_neighbors(node):
            if not visited[neighbor]:
                visited[neighbor] = True
                parent[neighbor] = node
                queue.push(neighbor)

    return None