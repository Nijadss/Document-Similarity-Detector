def merge(left, right):
    merged = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i]["score"] >= right[j]["score"]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    while i < len(left):
        merged.append(left[i])
        i += 1

    while j < len(right):
        merged.append(right[j])
        j += 1

    return merged


def merge_sort_similarity(results):
    if len(results) <= 1:
        return results

    mid = len(results) // 2
    left = merge_sort_similarity(results[:mid])
    right = merge_sort_similarity(results[mid:])
    return merge(left, right)
