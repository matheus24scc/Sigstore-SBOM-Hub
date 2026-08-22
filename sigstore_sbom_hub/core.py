import hashlib, json, os

def _sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def generate(directory):
    files = []
    for root, _, names in os.walk(directory):
        for n in names:
            fp = os.path.join(root, n)
            rel = os.path.relpath(fp, directory)
            files.append({"path": rel, "sha256": _sha(fp)})
    sbom = {"bomFormat": "CycloneDX", "specVersion": "1.5",
            "components": [{"type": "file", "name": f["path"],
                            "hashes": [{"alg": "SHA-256", "content": f["sha256"]}]} for f in files]}
    return sbom

def verify(sbom, directory):
    for c in sbom.get("components", []):
        fp = os.path.join(directory, c["name"])
        if not os.path.exists(fp):
            return False
        if _sha(fp) != c["hashes"][0]["content"]:
            return False
    return True
