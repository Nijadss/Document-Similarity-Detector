def print_document_summary(representations):
    print()
    print("Documents:")
    print()
    for rep in representations:
        print(f"{rep.doc_id}. {rep.doc_name} - {rep.word_count} words")


def print_similarity_results(sorted_results):
    print()
    print("Results:")
    print()
    for i in range(len(sorted_results)):
        item = sorted_results[i]
        print(f"{i + 1}. {item['doc1']} <--> {item['doc2']} : {item['score']:.4f}")

    print()
    print("Total pairs compared:", len(sorted_results))
    print()
