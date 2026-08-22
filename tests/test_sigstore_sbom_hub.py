import os, tempfile, json
from sigstore_sbom_hub import core

def test_generate_verify():
    d = tempfile.mkdtemp(); open(os.path.join(d, "a.txt"), "w").write("hi")
    sbom = core.generate(d)
    assert core.verify(sbom, d)

def test_tamper():
    d = tempfile.mkdtemp(); open(os.path.join(d, "a.txt"), "w").write("hi")
    sbom = core.generate(d)
    open(os.path.join(d, "a.txt"), "w").write("changed")
    assert not core.verify(sbom, d)

def test_format():
    d = tempfile.mkdtemp(); open(os.path.join(d, "a.txt"), "w").write("x")
    sbom = core.generate(d)
    assert sbom["bomFormat"] == "CycloneDX"
