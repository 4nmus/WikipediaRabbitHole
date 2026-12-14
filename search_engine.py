from collections import deque
from wikipedia_client import get_links



def bfs(start, goal, limit):

    queue = deque()
    visited = set()

    queue.append([start])
    visited.add(start)

    clicks = 0

    while queue:
        print(f"Iteration : {clicks}")


        if clicks > limit:
            print("No results")
            return

        for i in range(len(queue)):
            path = queue.popleft()
            article = path[clicks]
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

                    print("Path:")
                    for elem in path:
                        print(f"{elem} -> ", end='')

                    print(goal)
                    return

                if item in visited:
                    continue
                new = path.copy()
                new.append(item)
                queue.append(new)
                visited.add(item)

        clicks += 1

if __name__ == "__main__":
    start = "Google"
    goal = "IBM"
    limit = 20
    bfs(start, goal, limit)
