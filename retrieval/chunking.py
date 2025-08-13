import config

def read_and_chunk(filename, chunk_size, overlap):
    with open(filename, encoding=config.ENCODING) as f:
        text = f.read()
    chunks = []
    start = 0
    while start < len(text):
        end = min(len(text), start + chunk_size)
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks