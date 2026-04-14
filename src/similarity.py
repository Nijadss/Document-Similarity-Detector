def jaccard_similarity_from_hash_tables(table_a, table_b):
    keys_a = table_a.keys()
    keys_b = table_b.keys()

    intersection = 0
    for key in keys_a:
        if table_b.contains(key):
            intersection += 1

    union = len(keys_a)
    for key in keys_b:
        if not table_a.contains(key):
            union += 1

    if union == 0:
        return 0.0
    return intersection / union


def compute_all_pairwise_similarities(representations):
    results = []

    for i in range(len(representations)):
        for j in range(i + 1, len(representations)):
            doc_a = representations[i]
            doc_b = representations[j]
            score = jaccard_similarity_from_hash_tables(
                doc_a.shingle_table,
                doc_b.shingle_table,
            )
            results.append({
                "doc1": doc_a.doc_name,
                "doc2": doc_b.doc_name,
                "score": score,
            })

    return results
