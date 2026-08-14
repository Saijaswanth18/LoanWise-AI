# 🏦 LoanWise – Loan Approval Prediction System

LoanWise is a Machine Learning-based loan approval prediction system that predicts whether a loan application is likely to be approved based on applicant and loan-related information.

The project evaluates multiple Machine Learning classification algorithms and provides an interactive Gradio interface for making loan approval predictions.

---

## 📌 Project Overview

Loan approval decisions depend on several factors such as:

- Applicant income
- Coapplicant income
- Credit history
- Education
- Employment status
- Loan amount
- Loan term
- Property area
- Marital status
- Number of dependents

LoanWise processes these applicant details and uses a trained Machine Learning model to predict the loan approval status.

---

## 🎯 Objectives

- Predict loan approval using Machine Learning.
- Perform data preprocessing and exploratory data analysis.
- Engineer useful features from the available data.
- Compare multiple classification algorithms.
- Build an interactive prediction interface using Gradio.
- Save the trained Machine Learning model for deployment.

---

## 🛠️ Technologies Used

### Programming Language
- Python

### Machine Learning
- Scikit-learn
- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

### Data Processing
- Pandas
- NumPy

### Data Visualization
- Matplotlib
- Seaborn

### User Interface
- Gradio

### Development Environment
- Jupyter Notebook
- Google Colab
- Visual Studio Code
- Git & GitHub

---

## 📂 Project Structure

```text
LoanWise/
│
├── app.py
├── LoanPrediction.ipynb
├── loan_model.pkl
├── train_u6lujuX_CVtuZ9i.csv
├── requirements.txt
├── .gitignore
└── README.md
```

### File Description

| File | Description |
|------|-------------|
| `app.py` | Gradio application for loan prediction |
| `LoanPrediction.ipynb` | Complete Machine Learning workflow |
| `loan_model.pkl` | Saved trained Machine Learning model |
| `train_u6lujuX_CVtuZ9i.csv` | Loan prediction dataset |
| `requirements.txt` | Required Python libraries |
| `.gitignore` | Files excluded from Git |
| `README.md` | Project documentation |

---

## 🔄 Project Workflow

```text
Dataset
   ↓
Data Preprocessing
   ↓
Handling Missing Values
   ↓
Feature Engineering
   ↓
Label Encoding
   ↓
Train-Test Split
   ↓
Model Training
   ↓
Model Evaluation
   ↓
Model Comparison
   ↓
Save Trained Model
   ↓
Gradio Prediction Interface
   ↓
Loan Approval / Rejection
```

---

## 🧹 Data Preprocessing

The project performs the following preprocessing operations:

- Handling missing values
- Removing unnecessary columns
- Encoding categorical variables
- Preparing features for Machine Learning
- Splitting the dataset into training and testing sets

The `Loan_ID` column is removed because it does not contribute to the prediction.

Categorical variables are converted into numerical values using Label Encoding.

---

## ⚙️ Feature Engineering

Two additional features are created during the Machine Learning preprocessing stage.

### Total Income

```python
TotalIncome = ApplicantIncome + CoapplicantIncome
```

### EMI

```python
EMI = LoanAmount / Loan_Amount_Term
```

These engineered features are included in the Machine Learning input data.

---

## 🤖 Machine Learning Models

Three classification algorithms are evaluated:

### 1. Logistic Regression

```python
LogisticRegression(max_iter=1000)
```

### 2. Decision Tree

```python
DecisionTreeClassifier(random_state=42)
```

### 3. Random Forest

```python
RandomForestClassifier(
    n_estimators=200,
    random_state=42
)
```

---

## 📊 Model Performance

The models were evaluated using the test dataset.

| Model | Accuracy |
|-------|----------|
| Logistic Regression | **78.86%** |
| Random Forest | **76.42%** |
| Decision Tree | Evaluated in notebook |

The recorded results show that Logistic Regression achieved the highest accuracy among the reported model results.

The Random Forest model was trained with 200 estimators and saved as the deployed model file `loan_model.pkl`.

---

## 💾 Model Saving

The trained Random Forest model is saved using Python Pickle:

```python
import pickle

pickle.dump(rf, open("loan_model.pkl", "wb"))
```

The saved model can be loaded by the application without retraining the model.

---

## 🖥️ Application

LoanWise provides an interactive Gradio interface where users can enter:

- Gender
- Marital Status
- Dependents
- Education
- Self Employment Status
- Applicant Income
- Coapplicant Income
- Loan Amount
- Loan Term
- Credit History
- Property Area

The application processes the entered information and returns:

```text
✅ Loan Approved
```

or

```text
❌ Loan Rejected
```

---

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/LoanWise.git
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Navigate to the project

```bash
cd LoanWise
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

The Gradio interface will open locally in your browser.

---

## 📓 Running the Notebook

To run the complete Machine Learning workflow:

```bash
jupyter notebook LoanPrediction.ipynb
```

The notebook can also be opened using Visual Studio Code or Google Colab.

---

## 📈 Key Features

- Data preprocessing
- Exploratory Data Analysis
- Correlation analysis
- Feature engineering
- Categorical variable encoding
- Multiple Machine Learning models
- Model performance comparison
- Saved trained model
- Interactive Gradio interface
- Loan approval prediction

---

## 🔮 Future Scope

The project can be further improved by:

- Testing additional Machine Learning algorithms
- Improving model accuracy
- Hyperparameter tuning
- Adding probability/confidence scores
- Adding SHAP-based model explainability
- Connecting the application to a database
- Adding authentication and user management
- Deploying the application to a cloud platform

---

## ⚠️ Disclaimer

LoanWise is an educational/internship Machine Learning project.

The prediction provided by the system should not be considered an actual financial or lending decision.

---

## 👥 Team

### LoanWise – Loan Approval Prediction System

Developed collaboratively by:

1. **Vikkurthi Sai Jaswanth**
2. **Tejas**
3. **Jagadeesh**
4. **Jesse**
5. **Harsha Vardhan**

This project was developed as part of an internship to gain practical experience in Machine Learning, data preprocessing, model development, evaluation, and application deployment.

---

## 📜 License

This project is intended for educational and internship purposes.