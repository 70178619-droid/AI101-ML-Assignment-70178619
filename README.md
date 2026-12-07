# AI101 ML Assignment: Training ML Models on Three Data Modalities

| | |
|---|---|
| **Name** | Dawood Mustafa |
| **SAP ID** | 70178619 |
| **GitHub** | [70178619-droid/AI101-ML-Assignment-70178619](https://github.com/70178619-droid/AI101-ML-Assignment-70178619) |
| **Section** | SECTION |
| **Course** | AI-101 Introduction to Artificial Intelligence, Fall 2026 (Dr. Muhammad Awais) |
| **Graded tasks** | **A1** (Pool A), **B1** (Pool B), **C3** (Pool C) |
| **Bonus tasks** | A2, A3, B2, B3, C1, C2 (all nine attempted) |

## Tasks

| ID | Task | Notebook | Report | Headline test result |
|---|---|---|---|---|
| A1 | Breast cancer diagnosis | [A1_notebook.ipynb](A1_Breast_Cancer/A1_notebook.ipynb) | [PDF](A1_Breast_Cancer/report/70178619_A1_Report.pdf) | RBF-SVM F1 0.963, ROC-AUC 0.993; recall 0.976 at tuned threshold |
| A2 | Concrete compressive strength | [A2_notebook.ipynb](A2_Concrete_Strength/A2_notebook.ipynb) | [PDF](A2_Concrete_Strength/report/70178619_A2_Report.pdf) | Gradient boosting RMSE 4.31-4.49 MPa, R² 0.93 |
| A3 | Dry bean variety recognition | [A3_notebook.ipynb](A3_Dry_Bean/A3_notebook.ipynb) | [PDF](A3_Dry_Bean/report/70178619_A3_Report.pdf) | RBF-SVM macro-F1 0.937 |
| B1 | Fraudulent job-posting detection | [B1_notebook.ipynb](B1_Fake_Job_Postings/B1_notebook.ipynb) | [PDF](B1_Fake_Job_Postings/report/70178619_B1_Report.pdf) | LightGBM fraud F1 0.899, PR-AUC 0.961 |
| B2 | Wine critic-score prediction | [B2_notebook.ipynb](B2_Wine_Reviews/B2_notebook.ipynb) | [PDF](B2_Wine_Reviews/report/70178619_B2_Report.pdf) | LightGBM MAE 1.109 points, R² 0.788 |
| B3 | Clothing review star rating | [B3_notebook.ipynb](B3_Clothing_Reviews/B3_notebook.ipynb) | [PDF](B3_Clothing_Reviews/report/70178619_B3_Report.pdf) | Balanced LogReg macro-F1 0.492 (5-class), 0.653 (3-class) |
| C1 | English → Urdu translation | [C1_notebook.ipynb](C1_English_Urdu_Translation/C1_notebook.ipynb) | [PDF](C1_English_Urdu_Translation/report/70178619_C1_Report.pdf) | BiGRU+attention BLEU 5.1 / chrF 20.9; MarianMT BLEU 25.7 / chrF 46.4 |
| C2 | XSum news summarisation | [C2_notebook.ipynb](C2_News_Summarisation/C2_notebook.ipynb) | [PDF](C2_News_Summarisation/report/70178619_C2_Report.pdf) | t5-small ROUGE-1/2/L 28.6/8.1/22.0; 15 of 20 summaries hallucinate |
| C3 | Flickr8k image captioning | [C3_notebook.ipynb](C3_Image_Captioning/C3_notebook.ipynb) | [PDF](C3_Image_Captioning/report/70178619_C3_Report.pdf) | InceptionV3 + beam-5 BLEU-1 0.601, BLEU-4 0.196 |

## Repository layout

```
AI101-ML-Assignment-70178619/
├── README.md
├── AI_DISCLOSURE.md
├── requirements.txt
├── .gitignore
└── <TaskID>_<Name>/
    ├── <TaskID>_notebook.ipynb   executed, with outputs
    ├── results.json              every number reported, written by the notebook
    ├── figures/                  figures saved by the notebook
    ├── data/README.md            how to obtain the dataset (data is not committed)
    └── report/
        ├── 70178619_<TaskID>_Report.pdf
        └── source/               LaTeX source (two-column template, compiles with pdflatex or on Overleaf)
```

## How to run

```bash
pip install -r requirements.txt
# put each dataset where its data/README.md says (several notebooks download automatically)
cd A1_Breast_Cancer && jupyter nbconvert --to notebook --execute --inplace A1_notebook.ipynb
```

Each notebook runs top to bottom, saves its figures to `figures/` and writes `results.json`. Every number in the reports
comes from these files (the results tables in the reports are generated from `results.json`).

**Reproducibility.** Random seed 42 everywhere (NumPy, scikit-learn, PyTorch, TensorFlow). All scalers, encoders,
vectorisers, tokenisers and vocabularies are fitted on the training split only; each test set is used once.

**Compute.** All notebooks were executed on a 2-core x86-64 CPU without a GPU (Python 3.13). Pool A and B run in
1-30 minutes each. Pool C models were trained on CPU with the budgets stated in each report (C1: 50k pairs, 5 epochs,
64 min; C2: Model 1 3 epochs, 103 min, and t5-small 2 epochs on 3,000 articles, 56 min; C3: 81 min for both decoders). On a
Colab/Kaggle GPU they run much faster (the code uses CUDA automatically when available). C1 and C2 checkpoint after
every epoch (T5 every 100 steps) and cache decoded outputs in `data/work/`, so an interrupted run resumes instead of
starting over; delete that folder to retrain from scratch.

**Data sources.** Where the official host (UCI, Kaggle) was unreachable from the compute environment, the notebooks fall
back to byte-identical public mirrors (CRAN packages for UCI tables, GitHub mirrors for Kaggle CSVs and Flickr8k). Each
`data/README.md` lists the official source and the mirror.

## AI use

See [AI_DISCLOSURE.md](AI_DISCLOSURE.md).
