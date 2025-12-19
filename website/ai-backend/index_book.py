import os
from langchain_text_splitters import RecursiveCharacterTextSplitter

BOOK_PATH = "../docs"

def load_markdown_files():
    all_text = ""

    for root, dirs, files in os.walk(BOOK_PATH):
        for file in files:
            if file.endswith(".md"):
                file_path = os.path.join(root, file)
                with open(file_path, "r", encoding="utf-8") as f:
                    all_text += f.read() + "\n"

    return all_text


def split_text(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    return splitter.split_text(text)


if __name__ == "__main__":
    text = load_markdown_files()
    chunks = split_text(text)

    print("✅ Book loaded")
    print("📦 Total chunks:", len(chunks))
    print("📄 Sample chunk:\n", chunks[0][:300])
