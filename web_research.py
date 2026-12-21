from ddgs import DDGS


def search_web(topic):
    results_list = []

    with DDGS() as search:
        results = search.text(topic, max_results=5)

        for result in results:
            results_list.append(
                {
                    "title": result.get("title", ""),
                    "link": result.get("href", ""),
                    "summary": result.get("body", ""),
                }
            )

    return results_list


if __name__ == "__main__":
    topic = input("Enter a research topic: ")

    results = search_web(topic)

    for number, result in enumerate(results, start=1):
        print("\nResult:", number)
        print("Title:", result["title"])
        print("Link:", result["link"])
        print("Summary:", result["summary"])
