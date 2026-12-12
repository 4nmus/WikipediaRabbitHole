
import requests
from wikipedia_client import get_links


def main():

    print("Wikipedia Rabbit Hole")
    print("-" * 30)
    topic = input("Enter a Wikipedia topic: ")

    if not topic:
        print("No topic selected")
        return

    try:
        links = get_links(topic)

        print(f"Article: {topic}")
        print(f"Total links found: {len(links)}")
        print("First connected articles:")
        for index, link in enumerate(links[:20], start=1):
            print(f"{index} - {link}")

    except (requests.RequestException, ValueError, RuntimeError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
