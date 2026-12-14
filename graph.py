from collections import defaultdict
from collections import deque
#going to be a undirected graph
class countryGraph:

    def __init__(self):
        self.adj = defaultdict(set)

    #turn the hard coded borders into something we can actually run a bfs on
    def build_graph_from_border(self, borders):
        for c1, c2 in borders:
            self.add(c1,c2)

    #add the reverse edge, since it's possible (for the most part) to travel back and forth from a country
    def add(self, u, v):
        self.adj[u].add(v)
        self.adj[v].add(u)

    def contains_country(self, country):
        return country in self.adj

    def bfs(self, src, dest):
        if src == dest:
            return [src]

        queue = deque([(src, [src])])
        prev = {src}

        while queue:
            cur, route = queue.popleft()
            print(queue.popleft)

            for country in self.adj.get(cur, []):
                if country == dest:
                    return route + [country]

                if country not in prev:
                    prev.add(country)
                    queue.append((country, route + [country]))
        return None
