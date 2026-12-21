# Machine Learning Journey

A complete, structured, hands-on repository documenting my **Machine Learning Journey** — from **Python/NumPy/Pandas Foundations and Exploratory Data Analysis (EDA)** through **Supervised Learning, Ensemble Methods, Hyperparameter Tuning, Unsupervised Learning (Clustering & PCA), and Model Deployment with Streamlit**.  

Every concept, notebook, dataset, and end-to-end project is organized step by step so it is easy to navigate, run, and revisit.

---

## Learning Roadmap

| # | Module | Key Concepts Covered | Notebook |
|---|--------|----------------------|----------|
| 01 | **Exploratory Data Analysis** | NumPy & Pandas basics, missing/duplicate checks, aggregations, Matplotlib & Seaborn plots | [01_exploratory_data_analysis.ipynb](notebooks/01_exploratory_data_analysis.ipynb) |
| 02 | **Regression Models** | Linear, Polynomial, Ridge, Lasso, ElasticNet, MAE/MSE/RMSE/R² | [02_regression_models.ipynb](notebooks/02_regression_models.ipynb) |
| 03 | **Classification Models** | Logistic Regression, KNN, Naive Bayes, Decision Tree, Random Forest, SVM, ROC-AUC | [03_classification_models.ipynb](notebooks/03_classification_models.ipynb) |
| 04 | **Ensemble Learning** | Stacking Classifier, Bagging (Random Forest), Boosting (AdaBoost, Gradient Boosting, XGBoost) | [04_ensemble_learning.ipynb](notebooks/04_ensemble_learning.ipynb) |
| 05 | **Hyperparameter Tuning** | Exhaustive `GridSearchCV` and `RandomizedSearchCV` on KNN & SVM | [05_hyperparameter_tuning.ipynb](notebooks/05_hyperparameter_tuning.ipynb) |
| 06 | **Clustering Models** | K-Means Clustering, Elbow Method, and Density-Based Clustering (`DBSCAN`) | [06_clustering_models.ipynb](notebooks/06_clustering_models.ipynb) |
| 07 | **Dimensionality Reduction** | Feature scaling (`StandardScaler`) and Principal Component Analysis (`PCA`) | [07_dimensionality_reduction_pca.ipynb](notebooks/07_dimensionality_reduction_pca.ipynb) |

---

## Projects & Deployed App

| Project | Description | Entry Point |
|---------|-------------|-------------|
| **Heart Disease Prediction (+ Streamlit App)** | Clinical data EDA, multi-model comparison (Logistic Regression, KNN, Naive Bayes, Decision Tree, SVM), model export (`joblib`), and an interactive Streamlit web app | [Notebook](projects/heart_disease_prediction/heart_disease_prediction.ipynb) · [Streamlit App](projects/heart_disease_prediction/app.py) |
| **Titanic Survival Prediction** | EDA, missing-value imputation, feature encoding, and classification on Titanic passenger data | [Notebook](projects/titanic_survival_prediction/titanic_survival_analysis.ipynb) |
| **Insurance Cost EDA & Feature Engineering** | Healthcare insurance data cleaning, visualization, feature extraction, `StandardScaler`, Pearson correlation, and Chi-Square tests | [Notebook](projects/insurance_cost_analysis/insurance_cost_analysis.ipynb) |

---

## Repository Structure

```text
Machine-learning-Journey/
├── notebooks/                           # Step-by-step ML modules (01 to 07)
│   ├── 01_exploratory_data_analysis.ipynb
│   ├── 02_regression_models.ipynb
│   ├── 03_classification_models.ipynb
│   ├── 04_ensemble_learning.ipynb
│   ├── 05_hyperparameter_tuning.ipynb
│   ├── 06_clustering_models.ipynb
│   └── 07_dimensionality_reduction_pca.ipynb
├── projects/                            # End-to-end ML projects & app
│   ├── heart_disease_prediction/        # Notebook, dataset, saved KNN model & Streamlit app
│   ├── insurance_cost_analysis/         # Insurance EDA & feature engineering notebook + CSV
│   └── titanic_survival_prediction/     # Titanic survival classification notebook
├── datasets/                            # Shared CSV datasets used across notebooks
├── scripts/                             # Standalone Python analysis scripts
│   └── numpy_threat_analysis.py
├── artifacts/                           # Generated summary reports (.csv)
├── requirements.txt                     # Python dependencies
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

3. **Run Jupyter Notebooks or standalone scripts**
   ```bash
   jupyter notebook
   python scripts/numpy_threat_analysis.py
   ```

4. **Launch the Heart Disease Prediction Streamlit App**
   ```bash
   cd projects/heart_disease_prediction
   streamlit run app.py
   ```

---

## Core Tech Stack

- **Language:** Python
- **Data Manipulation & Statistics:** NumPy, Pandas, SciPy
- **Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-Learn, XGBoost
- **Model Persistence & Deployment:** Joblib, Streamlit
