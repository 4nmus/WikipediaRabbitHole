
import requests
from wikipedia_client import get_links
from search_engine import parallel_bfs

def main():

    print("Wikipedia Rabbit Hole")
    print("-" * 30)
    topic = input("Enter a Wikipedia topic: ")
    goal = input('Enter end topic: ')

    if not topic or not goal:
        print("No topic selected")
        return

    try:
        parallel_bfs(topic, goal, 20)

    except (requests.RequestException, ValueError, RuntimeError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
