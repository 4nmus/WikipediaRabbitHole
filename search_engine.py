from collections import deque
from wikipedia_client import get_links
import threading

ignore = {
    "ISBN (identifier)",
    "ISSN (identifier)",
    "Doi (identifier)",
    "PMID (identifier)",
    "PMC (identifier)",
    "OCLC (identifier)",
    "Bibcode (identifier)",
    "JSTOR (identifier)",
    "Wayback Machine",
    "Internet Archive",
    "Wikimedia Commons"
}

def parallel_bfs(start: str, goal: str, limit=5):
    """
    Launch 2 bfs searches from start and from goal.
    """

    forward = {start: [start]}
    backward = {goal: [goal]}

    stop = threading.Event()
    lock = threading.Lock()

    def bfs(source, visited, other):
        queue = deque([[source]])

        while queue and not stop.is_set():
            path = queue.popleft()
            if len(path) - 1 >= limit:
                continue


            try:
                articles = get_links(path[-1])
            except ValueError:
                print(f"Skipped {path[-1]}")
                continue

            for item in articles:
                with lock:
                    if stop.is_set():
                        return

                    if item in visited or item in ignore:
                        continue

                    new_path = path + [item]
                    visited[item] = new_path

                    if item in other:
                        print(f"Meeted at {item}")
                        print(" -> ".join(forward[item]))
                        print(" -> ".join(backward[item]))

                        stop.set()
                        return

                queue.append(new_path)

    t1 = threading.Thread(target=bfs, args=(start, forward, backward))
    t2 = threading.Thread(target=bfs, args=(goal, backward, forward))

    t1.start()
    t2.start()
    t1.join()
    t2.join()

    if not stop.is_set():
        print("No results")

if __name__ == "__main__":
    start = "Google"
    goal = "Big data"
    limit = 20
    parallel_bfs(start, goal, limit)
