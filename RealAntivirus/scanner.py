import os
import hashlib

def get_file_hash(filepath):
    hasher = hashlib.md5()
    with open(filepath, 'rb') as f:
        buf = f.read()
        hasher.update(buf)
    return hasher.hexdigest()

def load_signatures():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    sig_path = os.path.join(base_dir, 'signatures.txt')
    try:
        with open(sig_path, 'r') as f:
            return set(line.strip() for line in f)
    except FileNotFoundError:
        print(f"[ERROR] signatures.txt not found at: {sig_path}")
        return set()

def scan_directory(path):
    infected = []
    signatures = load_signatures()
    for root, dirs, files in os.walk(path):
        for file in files:
            try:
                full_path = os.path.join(root, file)
                file_hash = get_file_hash(full_path)
                if file_hash in signatures:
                    infected.append(full_path)
            except Exception:
                continue
    return infected