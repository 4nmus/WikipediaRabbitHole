from collections import deque
from wikipedia_client import get_links



def bfs(start, goal, limit):

    queue = deque()
    visited = set()

    queue.append(start)
    visited.add(start)

    clicks = 0

    while queue:
        print(f"Iteration : {clicks}")

        if clicks > limit:
            print("No results")
            return

        for _ in range(len(queue)):
            article = queue.popleft()
            print(f"Checking {article}")

            try:
                articles = get_links(article)
            except ValueError as error:
                print(f'Skipped : {error}')
                continue

            for item in articles:

                if item.lower() == goal.lower():
                    print("FOUND!")
                    print(f"clicks = {clicks + 1}")
                    return

                if item in visited:
                    continue
                queue.append(item)
                visited.add(item)

        clicks += 1

if __name__ == "__main__":
    start = "Google"
    goal = "IBM"
    limit = 20
    bfs(start, goal, limit)
