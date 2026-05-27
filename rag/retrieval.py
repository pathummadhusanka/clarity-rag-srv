import numpy as np
from rag.store import get
from rag.embeddings import embed

def search(query, top_k=3):
	docs = get()

	if not docs:
		return []
	
	q = embed(query)
	vectors = np.array([d['vector'] for d in docs])

	scores = np.dot(vectors, q) / (
		np.linalg.norm(vectors, axis=1) * np.linalg.norm(q)
	)

	idx = np.argsort(scores)[-top_k:][::-1]

	results = []

	for i in idx:
		results.append({
			"chunk_id": docs[i]["chunk_id"],
            "text": docs[i]["text"],
            "score": float(scores[i])
		})

	return results