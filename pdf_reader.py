from pypdf import PdfReader


def read_document(file_name):

    if file_name.lower().endswith(".txt"):
        with open(file_name, "r", encoding="utf-8") as file:
            text = file.read()

    elif file_name.lower().endswith(".pdf"):
        reader = PdfReader(file_name)

        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

    else:
        return "Unsupported file format. Please use PDF or TXT."

    return text


if __name__ == "__main__":
    file_name = input("Enter your PDF or TXT file name: ")

    try:
        document_text = read_document(file_name)

        print("\nDocument read successfully!")
        print("\nDocument Content:")
        print(document_text[:2000])

    except Exception as e:
        print("Error reading document:", e)
