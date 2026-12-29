def hit_at_k(retrieved_chunks, expected_chunks, k):
    expected_chunks_set = set(expected_chunks)

    for chunk in retrieved_chunks[:k]:
        if chunk in expected_chunks_set:
            return 1

    return 0

def recall_at_k(retrieved_chunks, expected_chunks, k):
    expected_chunks_set = set(expected_chunks)

    if not expected_chunks_set:
        return 0.0

    count = 0

    for chunk in retrieved_chunks[:k]:
        if chunk in expected_chunks_set:
            count += 1
            expected_chunks_set.remove(chunk)

    return count / len(set(expected_chunks))

def reciprocal_rank(retrieved_chunks, expected_chunks, k):
    expected_chunks_set = set(expected_chunks)

    for i, chunk in enumerate(retrieved_chunks[:k], start=1):
        if chunk in expected_chunks_set:
            return 1 / i

    return 0.0