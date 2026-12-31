"""Train the network of the app: EfficientNet-B0, 3 classes, learned on ImageNet first and then on these photos.

    python train/train.py          # needs a graphics card (about 5 minutes on a Tesla T4); writes model/

The model of the app was trained with this code on Kaggle; model/report.json holds the numbers of that run.
Data: iBean, Makerere AI Lab and NaCRRI Uganda, 2020, MIT. It comes from Hugging Face by itself.
"""
import json
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
MODEL, RAW = ROOT / "model", ROOT / "data" / "raw"
ARCH, EPOCHS, SPEED = "efficientnet_b0", 12, 5e-4
SHOW = [4, 22, 2, 8, 14, 19]   # examples for the page, chosen from 24 random test photos
SOURCE = "Beans leaf photos (Makerere AI Lab), MIT"
MEAN, STD = [0.485, 0.456, 0.406], [0.229, 0.224, 0.225]


def data():
    """Classes, then (path, class) for training, validation and test, split by the authors"""
    import pandas as pd
    from huggingface_hub import hf_hub_download
    parts = []
    for part in ("train", "validation", "test"):
        folder, items = RAW / part, []
        folder.mkdir(parents=True, exist_ok=True)
        table = pd.read_parquet(hf_hub_download("AI-Lab-Makerere/beans", f"data/{part}-00000-of-00001.parquet", repo_type="dataset"))
        for i, (image, y) in enumerate(zip(table.image, table.labels)):
            path = folder / f"{i}.jpg"
            path.write_bytes(image["bytes"])
            items.append((path, int(y)))
        parts.append(items)
    return ["angular_leaf_spot", "bean_rust", "healthy"], *parts


def load(path):
    image = Image.open(path).convert("RGB")
    image.thumbnail((512, 512))
    return image


def colours(items):
    """Baseline: how much of each of 64 colours the photo holds, without any shapes"""
    def one(item):
        a = np.asarray(load(item[0]).resize((64, 64))) // 64
        code = a[..., 0] * 16 + a[..., 1] * 4 + a[..., 2]
        return np.sqrt(np.bincount(code.ravel(), minlength=64) / code.size)
    with ThreadPoolExecutor(4) as pool:
        return np.array(list(pool.map(one, items)))


def answers(items):
    return np.array([y for _, y in items])


def scores(true, pred):
    return {"accuracy": 100 * float(accuracy_score(true, pred)), "f1": 100 * float(f1_score(true, pred, average="macro", zero_division=0))}


def baseline(train, test):
    return scores(answers(test), LogisticRegression(C=10, max_iter=3000).fit(colours(train), answers(train)).predict(colours(test)))


def finished(items):
    """Chances from the finished model, one photo at a time, with the code of the app"""
    from backend.app import look
    return np.array([look(Path(path).read_bytes()) for path, _ in items])


def network(classes):
    from torch.nn import Linear
    from torchvision import models
    model = models.efficientnet_b0(weights="DEFAULT")
    model.classifier[-1] = Linear(model.classifier[-1].in_features, classes)
    return model


def learn(train, val, classes):
    """AdamW with one rise and fall of the speed; the epoch with the best validation F1 is kept"""
    import torch
    from torch.utils.data import DataLoader, Dataset
    from torchvision import transforms as T
    plain = T.Compose([T.Resize(256), T.CenterCrop(224), T.ToTensor(), T.Normalize(MEAN, STD)])
    changed = T.Compose([T.RandomResizedCrop(224, scale=(0.6, 1.0)), T.RandomHorizontalFlip(), T.ColorJitter(0.2, 0.2, 0.2),
                         T.ToTensor(), T.Normalize(MEAN, STD)])

    class Photos(Dataset):
        def __init__(self, items, steps):
            self.items, self.steps = items, steps

        def __len__(self):
            return len(self.items)

        def __getitem__(self, i):
            return self.steps(load(self.items[i][0])), self.items[i][1]

    def predict(model):
        model.eval()
        with torch.no_grad():
            return np.concatenate([model(x.cuda()).float().argmax(1).cpu().numpy() for x, _ in DataLoader(Photos(val, plain), 64, num_workers=2)])

    random.seed(42), np.random.seed(42), torch.manual_seed(42)
    model = network(classes).cuda()
    loader = DataLoader(Photos(train, changed), 64, shuffle=True, num_workers=2, drop_last=True)
    optimizer = torch.optim.AdamW(model.parameters(), lr=SPEED, weight_decay=0.05)
    schedule = torch.optim.lr_scheduler.OneCycleLR(optimizer, SPEED, total_steps=EPOCHS * len(loader), pct_start=0.15)
    scaler, best, kept = torch.amp.GradScaler("cuda"), -1, None
    for epoch in range(EPOCHS):
        model.train()
        for x, y in loader:
            with torch.amp.autocast("cuda"):
                loss = torch.nn.functional.cross_entropy(model(x.cuda()), y.cuda(), label_smoothing=0.05)
            optimizer.zero_grad()
            scaler.scale(loss).backward()
            scaler.step(optimizer)
            scaler.update()
            schedule.step()
        f1 = scores(answers(val), predict(model))["f1"]
        print(f"epoch {epoch + 1}: validation F1 {f1:.1f}")
        if f1 > best:
            best, kept = f1, {k: v.cpu().clone() for k, v in model.state_dict().items()}
    model.load_state_dict(kept)
    return model.eval().cpu()


def main():
    import torch
    names, train, val, test = data()
    print(len(train), "training,", len(val), "validation,", len(test), "test photos,", len(names), "classes")
    base = baseline(train, test)
    model = learn(train, val, len(names))
    file = MODEL / "download" / "model.onnx"
    file.parent.mkdir(parents=True, exist_ok=True)
    torch.onnx.export(model, torch.zeros(1, 3, 224, 224), str(file), input_names=["image"], output_names=["logits"],
                      dynamic_axes={"image": {0: "b"}, "logits": {0: "b"}}, opset_version=17, dynamo=False)
    report = {"facts": {}, "labels": names, "arch": ARCH, "data": SOURCE, "input": {"resize": 256, "crop": 224, "mean": MEAN, "std": STD}}
    (MODEL / "report.json").write_text(json.dumps(report, indent=1))   # the app needs the names and sizes
    start = time.time()
    chance = finished(test)
    report["facts"] = {"train": len(train), "test": len(test), "classes": len(names), "ms": 1000 * (time.time() - start) / len(test),
                       "mb": file.stat().st_size / 1e6, **scores(answers(test), chance.argmax(1)), **{"base_" + k: v for k, v in base.items()}}
    (MODEL / "report.json").write_text(json.dumps(report, indent=1))
    pictures, examples = ROOT / "static" / "examples", []
    pictures.mkdir(exist_ok=True)
    chosen = random.sample(range(len(test)), 24)
    for number in SHOW:
        i = chosen[number]
        image = load(test[i][0])
        image.thumbnail((360, 360))
        image.save(pictures / f"{number}.jpg", quality=82)
        said = finished([(pictures / f"{number}.jpg", None)])[0]   # for the smaller copy that the page shows
        examples.append({"file": f"examples/{number}.jpg", "true": names[test[i][1]], "predicted": names[said.argmax()], "score": float(said.max())})
    (MODEL / "examples.json").write_text(json.dumps(examples, indent=1))
    print(json.dumps(report["facts"], indent=1))


if __name__ == "__main__":
    main()
