def chunk_text(text, size=500, overlap=100):
	chunks = []
	chunk_num = 0

	start = 0
	while start < len(text):
		chunk = {
			'chunk_id': f"chunk_{chunk_num}",
			'text': text[start:start+size]
		}

		chunks.append(chunk)

		start += size - overlap
		chunk_num += 1

	return chunks