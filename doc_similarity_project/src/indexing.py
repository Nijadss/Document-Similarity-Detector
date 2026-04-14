from hash_table import HashTable
from preprocessing import tokenize, create_shingles


class DocumentRepresentation:
    def __init__(self, doc_id, doc_name, tokens, shingle_table):
        self.doc_id = doc_id
        self.doc_name = doc_name
        self.tokens = tokens
        self.shingle_table = shingle_table
        self.word_count = len(tokens)
        self.unique_shingle_count = shingle_table.size


def build_document_representation(document, shingle_size=2, table_capacity=101):
    tokens = tokenize(document.text)
    shingles = create_shingles(tokens, shingle_size)

    shingle_table = HashTable(capacity=table_capacity)
    for i in shingles:
        shingle_table.increment(i)

    return DocumentRepresentation(
        doc_id=document.doc_id,
        doc_name=document.name,
        tokens=tokens,
        shingle_table=shingle_table,
    )
