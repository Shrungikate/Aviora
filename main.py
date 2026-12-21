from ddgs import DDGS

print("========================")
print("   AI RESEARCH AGENT")
print("========================")

topic = input("Enter your research topic: ").strip()

if topic == "":
    print("Please enter a valid topic!")

else:
    print("\nSearching the internet...")

    try:
        with DDGS() as search:
            results = search.text(topic, max_results=5)

        # Create a research report
        with open("research_report.txt", "w", encoding="utf-8") as file:
            file.write("AI RESEARCH REPORT\n")
            file.write("========================\n")
            file.write("Research Topic: " + topic + "\n\n")

            for number, result in enumerate(results, start=1):
                title = result.get("title", "")
                link = result.get("href", "")
                summary = result.get("body", "")[:300]

                print("\nResult", number)
                print("Title:", title)
                print("Link:", link)
                print("Summary:", summary)

                file.write(f"Result {number}\n")
                file.write("Title: " + title + "\n")
                file.write("Link: " + link + "\n")
                file.write("Summary: " + summary + "\n\n")

        print("\nResearch report saved successfully!")

    except Exception as e:
        print("Search error:", e)
