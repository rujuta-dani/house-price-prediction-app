# House Price Prediction using Machine Learning

## Overview

This project is a **Machine Learning-based web application** that predicts house prices based on various features such as area, number of rooms, location coordinates, and more.

The model is trained using real-world housing data and deployed using **Streamlit** for an interactive user experience.

---

##  Features

* Predict house prices based on user inputs
* Uses **Machine Learning models (Linear Regression & Random Forest)**
* Model comparison using evaluation metrics
* Handles skewed data using **log transformation**
* Converts predicted prices into **Indian Rupees (₹ Crores)**
* Interactive UI built with Streamlit

---

##  Machine Learning Workflow

1. Data Cleaning & Preprocessing
2. Feature Selection
3. Model Training:

   * Linear Regression
   * Random Forest Regressor
4. Model Evaluation using:

   * R² Score
   * Mean Absolute Error (MAE)
5. Model Selection (best performing model used for deployment)
6. Model Serialization using Pickle

---

##  Dataset Features

The model uses the following features:

* Number of Bedrooms
* Number of Bathrooms
* Living Area
* Lot Area
* Number of Floors
* Waterfront Presence
* Number of Views
* Condition of the House
* Grade of the House
* Area (excluding basement)
* Basement Area
* Built Year
* Renovation Year
* Latitude
* Longitude
* Number of Schools Nearby
* Distance from Airport

---

##  Tech Stack

* Python
* Pandas & NumPy
* Scikit-learn
* Streamlit
* Pickle

---

##  How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/rujuta-dani/house-price-prediction-app.git
cd 
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit App

```bash
streamlit run app.py
```

---

##  Screenshots

###  Input Interface (Part 1)

![Input 1](image.png)
###  Input Interface (Part 2)

![Input 2](image-1.png)

###  Prediction Output

![Output](image-2.png)
---

##  Sample Output

The model predicts house prices and displays them in:

 **Indian Rupees (₹ Crores)**

Example:

```
₹4.65 Crore
```

---

##  Key Learnings

* Understanding the importance of **feature selection**
* Comparing multiple ML models for better performance
* Handling skewed data using **log transformation**
* Importance of **feature consistency between training & deployment**
* Building and deploying ML models using **Streamlit**

---

##  Future Improvements

* Add location-based dropdown instead of manual coordinates
* Improve UI with better layout and styling
* Deploy app online (Streamlit Cloud)
* Use advanced models (XGBoost, Gradient Boosting)

---

##  Acknowledgements

Inspired by a guest lecture on AI/ML concepts, with independent implementation and enhancements.

---


