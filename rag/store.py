DB = {
	'chunks': [],
	'vectors': []
}

def add(chunks, vectors):
	DB['chunks'].extend(chunks)
	DB['vectors'].extend(vectors)


def get():
	return DB['chunks'], DB['vectors']