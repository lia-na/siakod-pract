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