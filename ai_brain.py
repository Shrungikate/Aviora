import requests

print("AI Research Agent Started!")


def ask_ai(question):

    url = "http://localhost:11434/api/generate"

    data = {"model": "qwen2.5:1.5b", "prompt": question, "stream": False}

    response = requests.post(url, json=data)

    result = response.json()

    return result["response"]


if __name__ == "__main__":
    question = input("Ask your AI: ")

    answer = ask_ai(question)

    print("\nAI Answer:")
    print(answer)
