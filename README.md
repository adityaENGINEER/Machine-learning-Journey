# Machine Learning Journey

A structured, hands-on repository documenting my complete **Machine Learning Journey** — from Exploratory Data Analysis and classical supervised/unsupervised algorithms to model validation, ensemble methods, Explainable AI (XAI), and production-ready ML pipelines.

This repository is organized as a step-by-step study and reference guide so that every concept, implementation, and workflow is easy to revisit and understand.

---

## Learning Roadmap & Modules

| # | Module | Key Concepts Covered | Notebook |
|---|--------|----------------------|----------|
| 01 | **Exploratory Data Analysis** | NumPy & Pandas basics, missing/duplicate checks, aggregations, Matplotlib & Seaborn plots | [01_exploratory_data_analysis.ipynb](notebooks/01_exploratory_data_analysis.ipynb) |
| 02 | **Regression Models** | Linear, Polynomial, Ridge, Lasso, ElasticNet, MAE/MSE/RMSE/R² | [02_regression_models.ipynb](notebooks/02_regression_models.ipynb) |
| 03 | **Classification Models** | Logistic Regression, KNN, Naive Bayes, Decision Tree, Random Forest, SVM, ROC-AUC | [03_classification_models.ipynb](notebooks/03_classification_models.ipynb) |
| 04 | **Unsupervised Clustering** | StandardScaler, K-Means, Elbow Method, Hierarchical Clustering, DBSCAN, PCA | [04_unsupervised_clustering.ipynb](notebooks/04_unsupervised_clustering.ipynb) |
| 05 | **Model Evaluation & Validation** | Cross-Validation, K-Fold, Stratified K-Fold, Learning Curves, Validation Curves | [05_model_evaluation_validation.ipynb](notebooks/05_model_evaluation_validation.ipynb) |
| 06 | **Hyperparameter Optimization** | GridSearchCV, RandomizedSearchCV, tuning vs. baseline comparison | [06_hyperparameter_optimization.ipynb](notebooks/06_hyperparameter_optimization.ipynb) |
| 07 | **Ensemble Methods** | Voting Classifier, Bagging, AdaBoost, Gradient Boosting | [07_ensemble_methods.ipynb](notebooks/07_ensemble_methods.ipynb) |
| 08 | **Explainable AI (XAI)** | Permutation Importance, PDP, ICE, SHAP, LIME | [08_explainable_ai_xai.ipynb](notebooks/08_explainable_ai_xai.ipynb) |
| 09 | **ML Pipelines & Production** | `Pipeline`, `ColumnTransformer`, preventing data leakage, imbalanced data, `joblib` serialization | [09_ml_pipelines_production.ipynb](notebooks/09_ml_pipelines_production.ipynb) |

---

## Repository Structure

```text
Machine-Learning-Journey/
├── notebooks/               # Numbered Jupyter notebooks (Module 01 to 09)
├── datasets/                # Cleaned CSV datasets used across notebooks
├── scripts/                 # Standalone Python analysis scripts
│   └── numpy_threat_analysis.py
├── artifacts/               # Saved models (.pkl) and generated reports (.csv)
├── requirements.txt         # Python dependencies
├── .gitignore
└── README.md
```

---

## Getting Started

1. **Clone the repository**
   ```bash
   git clone https://github.com/adityaENGINEER/Machine-Learning-Journey.git
   cd Machine-Learning-Journey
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
- **Model Interpretability:** SHAP, LIME
- **Serialization:** Joblib / Pickle
