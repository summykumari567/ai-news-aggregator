from datasketch import MinHash, MinHashLSH

lsh = MinHashLSH(threshold=0.9, num_perm=128)

def is_duplicate(text, idx):
    m = MinHash(num_perm=128)
    for word in text.split():
        m.update(word.encode("utf8"))

    result = lsh.query(m)
    if not result:
        lsh.insert(str(idx), m)
        return False
    return True