import os
import sys

from document_reader import read_documents
from indexing import build_document_representation
from similarity import compute_all_pairwise_similarities
from sorting import merge_sort_similarity
from display import (
    print_document_summary,
    print_hash_table_stats,
    print_similarity_results,
)


def main():
    if len(sys.argv) > 1:
        folder_path = sys.argv[1]
    else:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        folder_path = os.path.join(current_dir, "..", "data")

    try:
        documents = read_documents(folder_path)
    except FileNotFoundError as error:
        print(error)
        return

    if len(documents) < 2:
        print("Please provide at least 2 .txt files in the folder.")
        return

    print("Preprocessing steps: lowercase conversion, punctuation removal, tokenization")
    print("Representation used: 2-word shingles stored in a custom hash table")
    print("Similarity method  : Jaccard similarity on unique shingles")
    print("Sorting method     : Merge Sort (descending by score)")

    representations = []
    for document in documents:
        rep = build_document_representation(document, shingle_size=2, table_capacity=101)
        representations.append(rep)

    pairwise_results = compute_all_pairwise_similarities(representations)
    ranked_results = merge_sort_similarity(pairwise_results)

    print_document_summary(representations)
    print_hash_table_stats(representations)
    print_similarity_results(ranked_results)


if __name__ == "__main__":
    main()
