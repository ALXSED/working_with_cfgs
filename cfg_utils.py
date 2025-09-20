def get_path_lengths(cfg, entry):

    if entry not in cfg:
        return {}

    distances = {entry: 0}
    queue = [entry]

    while queue:
        node = queue.pop(0)
        for succ in cfg.get(node, []):
            if succ not in distances:
                distances[succ] = distances[node] + 1
                queue.append(succ)

    return distances


def reverse_postorder(cfg, entry):

    visited = set()
    postorder = []

    def dfs(node):
        if node in visited:
            return
        visited.add(node)
        for succ in cfg.get(node, []):
            dfs(succ)
        postorder.append(node)

    dfs(entry)
    return list(reversed(postorder))


def find_back_edges(cfg, entry):

    back_edges = []
    visited = set()
    stack = []

    def dfs(u):
        visited.add(u)
        stack.append(u)
        for v in cfg.get(u, []):
            if v in stack:
                back_edges.append((u, v))
            elif v not in visited:
                dfs(v)
        stack.pop()

    if entry in cfg:
        dfs(entry)

    return back_edges


def is_reducible(cfg, entry):

    index = {}
    lowlink = {}
    index_counter = [0]
    stack = []
    on_stack = set()
    sccs = []

    def strongconnect(v):
        index[v] = index_counter[0]
        lowlink[v] = index_counter[0]
        index_counter[0] += 1
        stack.append(v)
        on_stack.add(v)

        for w in cfg.get(v, []):
            if w not in index:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif w in on_stack:
                lowlink[v] = min(lowlink[v], index[w])

        if lowlink[v] == index[v]:

            scc = set()
            while True:
                w = stack.pop()
                on_stack.remove(w)
                scc.add(w)
                if w == v:
                    break
            if len(scc) > 1:
                sccs.append(scc)

    for node in cfg:
        if node not in index:
            strongconnect(node)

    for scc in sccs:
        entries = 0
        for n in cfg:
            for succ in cfg[n]:
                if succ in scc and n not in scc:
                    entries += 1
        if entries > 1:
            return False

    return True
