DB = {
	'documents': []
}

def add(documents):
	DB['documents'].extend(documents)


def get():
	return DB['documents']