# 🔒 **Bharat Suraksha Netra - The RakShak**

## 🚀 Overview
**Bharat Suraksha Netra** is an advanced **cybersecurity platform** designed to assist **Indian Public Sector Banks (PSBs)** in detecting and mitigating **malicious/phishing domains**. This system leverages **machine learning, deep learning, and advanced feature extraction techniques** to enhance security and expedite threat analysis.

---

## 📌 Features
✅ **Advanced URL Analysis**: Validates and analyzes suspicious URLs using multiple cybersecurity models.  
✅ **Machine Learning & Deep Learning Integration**: Utilizes **Random Forest, Gradient Boosting, XGBoost, LightGBM, and Neural Networks**.  
✅ **Real-time Security Insights**: Provides risk levels based on predictive analytics.  
✅ **Automated PDF Security Reports**: Generates professional security reports for banks and agencies.  
✅ **Flask API Backend**: A secure API-based infrastructure for URL threat intelligence.  
✅ **Streamlit Frontend Dashboard**: Interactive web interface for real-time security visualization.  

---

## 📂 Project Structure

```
📦 Bharat-Suraksha-Netra
├── � backend/                             # Flask Backend for API & Report Generation
│   ├── �📜 advanced-security-report-backend.py
│   ├── 📂 models/                          # Pretrained models storage
│   └── 📂 reports/                         # Auto-generated security reports
├── 📂 frontend/                            # Streamlit-based Web Dashboard
│   └── 📜 advanced-cybersecurity-frontend.py
├── 📂 Model Training/                      # ML Model Training & Feature Extraction
│   ├── 📜 advanced-model-training.py
│   └── 📂 models/                          # Trained models output
├── 📂 data/                                # Data for training/analysis
└── 📜 requirements.txt                     # Python dependencies
```

---

## ⚙️ Installation & Setup

### 🔹 Prerequisites
- Python **3.8+**
- **pip** (Package Manager)

### 🔹 Step 1: Set up a Virtual Environment
It is recommended to use a virtual environment to manage dependencies.

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 🔹 Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Application

To run the application, you need to start both the **Backend API** (Flask) and the **Frontend Dashboard** (Streamlit).

### Step 1️⃣: Start Backend API
Open a terminal, activate your virtual environment, and run the backend server:

```bash
cd backend
python advanced-security-report-backend.py
```
*The backend server will start at `http://localhost:5000`.*

### Step 2️⃣: Run the Web Dashboard
Open a **new** terminal window, activate your virtual environment, and run the frontend:

```bash
cd frontend
streamlit run advanced-cybersecurity-frontend.py
```
*The web dashboard should automatically open in your browser.*

---

## 🛡️ How to Use
1. **Enter a URL** in the Streamlit dashboard sidebar.
2. Click **Analyze URL**.
3. The system predicts the **risk level** using multiple AI models.
4. **View detailed security insights**, confidence scores, and feature analysis.
5. **Generate a PDF security report** if needed.

---

## 🤖 Tech Stack
🔹 **Frontend**: Streamlit, Plotly  
🔹 **Backend**: Flask, TensorFlow, Scikit-learn, XGBoost, LightGBM  
🔹 **Database**: Pandas (for lightweight storage)  
🔹 **Security APIs**: WHOIS, SSL Analysis, IP Geolocation  
