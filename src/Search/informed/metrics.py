import time
import tracemalloc


class SearchTracker:
    def __init__(self, algo_name):
        self.algo = algo_name
        self._started_trace = not tracemalloc.is_tracing()
        if self._started_trace:
            tracemalloc.start()
        else:
            tracemalloc.reset_peak()

        self.t0 = time.perf_counter()
        self._elapsed = None
        self._peak_bytes = 0
        self.explored = 0
        self.generated = 1
        self.max_frontier = 1
        self.edges = []

    def update_frontier(self, size):
        if size > self.max_frontier:
            self.max_frontier = size

    def add_edge(self, parent_lbl, child_lbl, action_name):
        self.edges.append((parent_lbl, child_lbl, action_name))

    def stop(self):
        """Freeze clock and peak memory before Graphviz rendering."""
        if self._elapsed is None:
            self._elapsed = time.perf_counter() - self.t0
            _, self._peak_bytes = tracemalloc.get_traced_memory()
            if self._started_trace:
                tracemalloc.stop()

    def build_result(self, dish, steps, cost, chart):
        self.stop()
        return {
            "algorithm": self.algo,
            "goal_dish": dish,
            "steps": steps,
            "total_cost": cost,
            "path_length": len(steps),
            "nodes_explored": self.explored,
            "nodes_generated": self.generated,
            "max_frontier": self.max_frontier,
            "peak_memory_kb": round(self._peak_bytes / 1024, 2),
            "time_ms": round(self._elapsed * 1000, 3),
            "tree_edges": self.edges,
            "graphviz_chart": chart,
        }


def compare_algorithms(ucs_res, astar_res):
    u_cost = ucs_res.get("total_cost")
    a_cost = astar_res.get("total_cost")
    both_solved = (u_cost is not None) and (a_cost is not None)

    u_nodes = ucs_res.get("nodes_explored", 0)
    a_nodes = astar_res.get("nodes_explored", 0)
    saved = u_nodes - a_nodes
    pct = round((saved / u_nodes) * 100, 1) if u_nodes > 0 else 0.0

    return {
        "both_solved": both_solved,
        "same_cost": both_solved and (u_cost == a_cost),
        "nodes_saved": saved,
        "reduction_pct": pct,
        "ucs_generated": ucs_res.get("nodes_generated", 0),
        "astar_generated": astar_res.get("nodes_generated", 0),
        "ucs_memory_kb": ucs_res.get("peak_memory_kb", 0),
        "astar_memory_kb": astar_res.get("peak_memory_kb", 0),
        "ucs_time_ms": ucs_res.get("time_ms", 0),
        "astar_time_ms": astar_res.get("time_ms", 0),
    }