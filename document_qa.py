from pdf_reader import read_document
from ai_brain import ask_ai

file_name = input("Enter your PDF or TXT file name: ")

try:
    document_text = read_document(file_name)

    if not document_text.strip():
        print("The document contains no readable text.")

    else:
        print("\nDocument loaded successfully!")

        question = input("\nWhat do you want to know from this document? ")

        prompt = f"""
        Answer the question using ONLY the information
        provided in the document below.

        If the answer is not present in the document,
        clearly say that it was not found.

        DOCUMENT:
        {document_text[:6000]}

        QUESTION:
        {question}

        Give a clear and well-organized answer.
        """

        answer = ask_ai(prompt)

        print("\nAI ANSWER:")
        print(answer)

except Exception as e:
    print("Error:", e)
