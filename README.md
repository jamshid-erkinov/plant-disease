# Is the bean leaf healthy?

Take a photo of a bean leaf. The app tells a healthy leaf from bean rust and angular leaf spot.

| 128 test photos, 3 classes | Correct | Macro F1 |
|---|---|---|
| Only colours (64-colour histogram + logistic regression) | 75.8% | 75.8 |
| EfficientNet-B0 | **97.7%** | **97.7** |

## Run it on your computer

You need Python 3.12. In this folder:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch.py                  # downloads the model, 16 MB, once
uvicorn backend.app:app --port 8000
```

Then open http://localhost:8000. To run the tests, open the notebook or train again:

```bash
pip install -r requirements-train.txt
pytest
python train/train.py
```

`train/train.py` needs a graphics card (about 5 minutes on a Tesla T4). The notebook works on a CPU.

## Data

iBean, Makerere AI Lab and NaCRRI, Uganda, 2020, MIT: https://github.com/AI-Lab-Makerere/ibean

## Limits

Only bean leaves and two diseases. The test has only 128 photos, one photo is almost 1%. It is not a replacement for an agronomist.

Code: MIT, Jamshid Erkinov. Live: https://jamshidbek-ml.work/plant-disease
