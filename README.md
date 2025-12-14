# Sales Prediction System 📊

## 📌 Project Overview
The **Sales Prediction System** is a data science project developed as part of the **CodeAlpha Data Science Internship**.  
This application predicts product sales based on advertising budgets spent on **TV**, **Radio**, and **Newspaper** using a **Linear Regression model**.

The project includes:
- Data analysis and visualization
- Machine learning model training
- A desktop GUI application with background image
- Interactive prediction and graph visualization

---

## 🧠 Problem Statement
Businesses invest heavily in advertising, but estimating the expected sales outcome is challenging.  
This project aims to predict sales values based on advertising expenditure, helping organizations make better marketing decisions.

---

## 🗂 Dataset
The dataset contains the following columns:
- **TV** – TV advertising budget
- **Radio** – Radio advertising budget
- **Newspaper** – Newspaper advertising budget
- **Sales** – Sales generated

The dataset is stored in the `data/advertising.csv` file.

---

## 🛠 Technologies Used
- **Python**
- **Pandas** – Data handling
- **NumPy** – Numerical operations
- **Matplotlib** – Data visualization
- **Scikit-learn** – Machine learning model
- **Joblib** – Model saving and loading
- **Tkinter** – Desktop GUI
- **Pillow** – Background image handling

---

## ⚙️ Project Structure
CodeAlpha_Sales_Prediction_GUI/
├── assets/
│   └── background.png
├── data/
│   └── advertising.csv
├── model/
│   └── sales_model.pkl
├── analysis_graphs.py
├── train_model.py
├── app.py
├── requirements.txt
└── README.md

## 🚀 How to Run the Project

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/CodeAlpha_Sales_Prediction_GUI.git
cd CodeAlpha_Sales_Prediction_GUI

### 2️⃣ Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

### 3️⃣ Install required libraries
pip install -r requirements.txt

### 4️⃣ Train the model
python train_model.py

### 5️⃣ Run the application
python app.py

### 🖥 Application Features

User-friendly desktop interface

Background image for better UI experience

Sales prediction based on advertising inputs

TV vs Sales graph visualization

Input validation and error handling

### 📊 Machine Learning Model

Algorithm Used: Linear Regression

Input Features: TV, Radio, Newspaper

Target Variable: Sales

The trained model is saved as sales_model.pkl and loaded dynamically in the GUI.

### ✅ Results

The system successfully predicts sales values based on advertising budgets.
Visual analysis shows a strong positive relationship between TV advertising and sales.

### 🧪 Error Handling & Validation

Handles empty inputs

Validates numeric values

Prevents negative budgets

Displays user-friendly error messages

### 📌 Future Improvements

Add more advanced models (Random Forest, XGBoost)

Deploy as a web application

Add more data visualizations

Improve UI design

### 👩‍💻 Author

Madushi Sulakshana
BSc (Hons) in Computer Science
CodeAlpha Data Science Intern