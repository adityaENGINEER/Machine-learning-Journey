# Machine Learning Journey

A structured, hands-on repository documenting my **Machine Learning Journey** — currently covering **Python/NumPy/Pandas Foundations, Exploratory Data Analysis (EDA), and Supervised Learning (Regression & Classification)**.

This repository is organized step by step so every concept, code example, and project is easy to revisit and understand.

---

## Learning Roadmap (Current Progress)

| # | Module | Key Concepts Covered | Notebook |
|---|--------|----------------------|----------|
| 01 | **Exploratory Data Analysis** | NumPy & Pandas basics, missing/duplicate checks, aggregations, Matplotlib & Seaborn plots | [01_exploratory_data_analysis.ipynb](notebooks/01_exploratory_data_analysis.ipynb) |
| 02 | **Regression Models** | Linear, Polynomial, Ridge, Lasso, ElasticNet, MAE/MSE/RMSE/R² | [02_regression_models.ipynb](notebooks/02_regression_models.ipynb) |
| 03 | **Classification Models** | Logistic Regression, KNN, Naive Bayes, Decision Tree, Random Forest, SVM, ROC-AUC | [03_classification_models.ipynb](notebooks/03_classification_models.ipynb) |

*(Additional modules and projects will be added progressively as I continue learning.)*

---

## Supervised Learning Projects

| Project | Description | Folder |
|---------|-------------|--------|
| **Titanic Survival Prediction** | EDA, missing-value imputation, feature encoding, and classification on Titanic passenger data | [titanic_survival_prediction](projects/titanic_survival_prediction/titanic_survival_analysis.ipynb) |
| **Heart Disease Prediction** | Clinical data EDA, feature correlation, and classification using `heart_disease_data.csv` | [heart_disease_prediction](projects/heart_disease_prediction/heart_disease_prediction.ipynb) |

---

## Repository Structure

```text
Machine-learning-Journey/
├── notebooks/               # Step-by-step Jupyter notebooks (EDA & Supervised Learning)
├── projects/                # Hands-on Supervised Learning projects
│   ├── titanic_survival_prediction/
│   └── heart_disease_prediction/
├── datasets/                # CSV datasets used across notebooks
├── scripts/                 # Standalone Python analysis scripts
│   └── numpy_threat_analysis.py
├── artifacts/               # Generated summary reports (.csv)
├── requirements.txt         # Python dependencies
├── .gitignore
└── README.md
```

---

## Getting Started

1. **Clone the repository**
   ```bash
   git clone https://github.com/adityaENGINEER/Machine-learning-Journey.git
   cd Machine-learning-Journey
   ```

2. **Create a virtual environment & install dependencies**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS / Linux:
   source .venv/bin/activate

   pip install -r requirements.txt
   ```

3. **Run the standalone script or launch Jupyter**
   ```bash
   python scripts/numpy_threat_analysis.py
   jupyter notebook
   ```

---

## Core Tech Stack

- **Language:** Python
- **Data Manipulation:** NumPy, Pandas
- **Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-Learn
