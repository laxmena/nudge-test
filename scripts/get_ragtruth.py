"""Download RAGTruth at the commit the study used and rebuild stimuli/items_ragtruth.json.

    uv run python scripts/get_ragtruth.py

Needed only to run judges on RAGTruth. Regenerating charts and tables does not need it.
The QA passages come from MS MARCO (non-commercial research use only): read
https://microsoft.github.io/msmarco/ before using them.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import urllib.request

COMMIT = "c103204b9ce28d6bbad859304bf30de72b8ed8fe"
SHA256 = "de60f802b8532e890f107ed01182e6a96840c0d9c01cd743435420689e85ad13"
ROOT = pathlib.Path(__file__).resolve().parents[1]

with tempfile.TemporaryDirectory() as tmp:
    for name in ("source_info.jsonl", "response.jsonl"):
        url = f"https://raw.githubusercontent.com/ParticleMedia/RAGTruth/{COMMIT}/dataset/{name}"
        print("downloading", url)
        urllib.request.urlretrieve(url, pathlib.Path(tmp) / name)
    subprocess.run([sys.executable, "-I", str(ROOT / "scripts/build_ragtruth.py"), tmp, COMMIT], check=True)

got = hashlib.sha256((ROOT / "stimuli/items_ragtruth.json").read_bytes()).hexdigest()
if got != SHA256:
    sys.exit(f"Built file differs from the one the study used (sha256 {got}).")
print("OK: identical to the items the study used.")
