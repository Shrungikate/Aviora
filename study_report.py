from pdf_reader import read_document
from ai_brain import ask_ai
from pdf_generator import create_pdf
from web_research import search_web

file_name = input("Enter your study file name: ")

try:
    document = read_document(file_name) if file_name.strip() else ""

    if file_name.strip() and not document.strip():
        print("No readable content found.")

    else:
        question = input("Enter your question: ")

        web_information = ""

        try:
            print("\nSearching online...")

            web_results = search_web(question)

            for number, result in enumerate(web_results, start=1):
                web_information += f"""
Result {number}
Title: {result["title"]}
Link: {result["link"]}
Summary: {result["summary"]}
"""

        except Exception as search_error:
            print("\nOnline search is currently unavailable.")
            print("AI will answer using its general knowledge.")
            web_information = "Online search was unavailable."

        prompt = f"""
You are an AI study and research assistant.

Use BOTH sources below to answer the question.

SOURCE 1: UPLOADED STUDY MATERIAL
{document[:6000]}

SOURCE 2: ONLINE RESEARCH
{web_information}

QUESTION:
{question}


INSTRUCTIONS:
1. Understand the user's question, even if it is short or has spelling mistakes.
2. Answer the question directly.
3. Give a clear explanation in simple English.
4. Use the uploaded study material first.
5. Use online research if the uploaded material does not contain enough information.
6. Organize the answer using headings and numbered points when useful.
7. Do not invent facts.
8. If the uploaded document and online research do not
   contain the answer, use your general AI knowledge.

9. Never say "No result found" if you can answer
   using your general knowledge.

10. If you use general knowledge, clearly mention
    that the answer is based on general AI knowledge.

11. Include relevant online source links when available.
"""

        print("\nAI is preparing your answer...")

        answer = ask_ai(prompt)

        print("\nGenerated Answer:")
        print(answer)

        pdf_choice = input("\nDo you want to generate a PDF? (yes/no): ")

        if pdf_choice.lower() == "yes":
            create_pdf(
                "AI STUDY REPORT",
                "Question: " + question + "\n\n" + answer,
                "study_answer.pdf",
            )
        else:
            print("\n ok! tell me whenever you want to.")


except Exception as e:
    print("Error:", e)
