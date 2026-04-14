import os


class Document:
    def __init__(self, doc_id, name, text):
        self.doc_id = doc_id
        self.name = name
        self.text = text


def read_documents(folder_path):
    documents = []

    if not os.path.isdir(folder_path):
        raise FileNotFoundError(f"Folder not found: {folder_path}")

    txt_files = []
    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            txt_files.append(filename)

    txt_files.sort()

    for i, filename in enumerate(txt_files, start=1):
        full_path = os.path.join(folder_path, filename)
        with open(full_path, "r", encoding="utf-8") as file:
            text = file.read()
        documents.append(Document(i, filename, text))

    return documents
