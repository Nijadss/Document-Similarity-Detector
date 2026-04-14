def print_document_summary(representations):
    print("=" * 70)
    print("DOCUMENTS LOADED")
    print("=" * 70)
    for rep in representations:
        print(f"Document ID: {rep.doc_id}")
        print(f"File Name   : {rep.doc_name}")
        print(f"Word Count  : {rep.word_count}")
        print(f"Unique 2-word shingles: {rep.unique_shingle_count}")
        print("-" * 70)



def print_hash_table_stats(representations):
    print("\n" + "=" * 70)
    print("HASH TABLE STATISTICS")
    print("=" * 70)
    for rep in representations:
        stats = rep.shingle_table.stats()
        print(f"Document: {rep.doc_name}")
        print(f"  Table capacity     : {stats['capacity']}")
        print(f"  Total entries      : {stats['entries']}")
        print(f"  Used buckets       : {stats['used_buckets']}")
        print(f"  Load factor        : {stats['load_factor']:.2f}")
        print(f"  Collisions         : {stats['collisions']}")
        print(f"  Largest bucket size: {stats['max_bucket_size']}")
        print("-" * 70)



def print_similarity_results(sorted_results):
    print("\n" + "=" * 70)
    print("RANKED SIMILARITY RESULTS")
    print("=" * 70)
    for rank, item in enumerate(sorted_results, start=1):
        print(
            f"{rank:02d}. {item['doc1']}  <-->  {item['doc2']}  |  "
            f"Jaccard similarity = {item['score']:.4f}"
        )

    print("\nTotal pairs compared:", len(sorted_results))
