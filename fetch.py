"""Downloads the model (16 MB) from Hugging Face into model/download. Run it once:   python fetch.py"""
import hashlib
import time
import urllib.request
from pathlib import Path

URL = "https://huggingface.co/Jamshidbek0722/plant-disease/resolve/096e300b6ca83264b6574b9a3570012d3b0fe141/"   # one fixed version
FILES = {   # name: SHA-256
    "model.onnx": "a3a3fb65bda28a7714b4bf94b844c3f2f10fa348ee7296416b9ea3d76fa43cd0",
}
FOLDER = Path(__file__).resolve().parent / "model" / "download"


def right(path, sha):
    return path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == sha


def fetch(name, sha):
    path = FOLDER / Path(name).name
    FOLDER.mkdir(parents=True, exist_ok=True)
    for pause in (0, 10, 30, 60, 120, 120):   # Hugging Face sometimes asks to wait
        if right(path, sha):
            return
        time.sleep(pause)
        try:
            urllib.request.urlretrieve(URL + name, path)
        except OSError as error:
            print(name, error)
    if not right(path, sha):
        raise SystemExit(f"{name} did not download, try again later")


if __name__ == "__main__":
    for name, sha in FILES.items():
        fetch(name, sha)
        print(FOLDER / Path(name).name)
