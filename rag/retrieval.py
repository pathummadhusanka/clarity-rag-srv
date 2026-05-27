import numpy as np
from rag.store import get
from rag.embeddings import embed

def search(query, top_k=3):
	chunks, vectors = get()

	if not vectors:
		return []
	
	q = embed(query)
	vectors = np.array(vectors)

	scores = np.dot(vectors, q) / (
		np.linalg.norm(vectors, axis=1) * np.linalg.norm(q)
	)

	idx = np.argsort(scores)[-top_k:][::-1]

	return [(chunks[i], float(scores[i])) for i in idx]