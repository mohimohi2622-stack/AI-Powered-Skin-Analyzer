📌 Overview

**AI-Powered Skin Analyzer** is a Python and Flask-based web application designed to provide an automated facial skin analysis experience.

The system accepts a facial image from the user, validates the uploaded image, detects and crops the face, performs image preprocessing and computer-vision-based skin analysis, calculates an overall skin score, and provides personalized skincare/cosmetic recommendations.

The application also supports **PDF report generation**, allowing users to save their analysis results.

---

## 🎯 Problem Statement

Choosing suitable skincare and cosmetic products can be difficult because skin characteristics vary from person to person.

This project aims to provide a simple and accessible system that analyzes visible facial characteristics from an uploaded image and presents the results in an easy-to-understand format.

---

## ✨ Key Features

* 📷 Facial image upload
* 👤 Single-face validation
* 🔍 Face detection and face cropping
* 🖼️ Image preprocessing
* 🎨 Skin tone analysis
* 🧴 Skin type estimation
* 🔴 Acne detection
* 👁️ Dark-circle analysis
* 🟤 Dark-spot analysis
* ✨ Skin texture analysis
* 🔥 Redness analysis
* 💡 Brightness analysis
* 📊 Overall skin condition scoring
* 💄 Personalized skincare/cosmetic recommendations
* 📄 Downloadable PDF analysis report
* 🌐 User-friendly web interface
* ⚠️ Image validation for unsuitable uploads

---

## 🔄 System Workflow

```text
                User
                  │
                  ▼
          Upload Facial Image
                  │
                  ▼
          Image Validation
                  │
                  ▼
            Face Detection
                  │
                  ▼
            Face Cropping
                  │
                  ▼
          Image Preprocessing
                  │
                  ▼
        Skin Feature Analysis
                  │
        ┌─────────┼─────────┐
        ▼         ▼         ▼
     Skin Tone  Skin Type  Visible
                          Conditions
                              │
                              ▼
                       Score Calculation
                              │
                              ▼
                   Product Recommendation
                              │
                              ▼
                       PDF Report
```

---

## 🧠 Skin Analysis

The system evaluates multiple visible characteristics from the uploaded facial image, including:

| Analysis      | Description                                                         |
| ------------- | ------------------------------------------------------------------- |
| Skin Tone     | Estimates the general skin tone category                            |
| Skin Type     | Estimates characteristics such as dry, normal, oily, or combination |
| Acne          | Detects visible acne-like regions                                   |
| Dark Circles  | Estimates darkness around the eye region                            |
| Dark Spots    | Identifies visible darker regions                                   |
| Texture       | Evaluates visible skin texture                                      |
| Redness       | Estimates reddish regions                                           |
| Brightness    | Measures facial brightness                                          |
| Overall Score | Combines analysis results into an overall score                     |

---

## 💡 Recommendation System

Based on the analyzed skin characteristics, the system provides personalized product recommendations.

The recommendation process considers the available product information and the analysis results to identify potentially suitable skincare/cosmetic products.

The product dataset is maintained separately in:

```text
datasets/products.csv
```

---

## 📄 PDF Report Generation

The application generates a downloadable PDF report containing the user's analysis results.

The report can include:

* Skin analysis results
* Individual scores
* Overall score
* Detected characteristics
* Recommended products

PDF generation is implemented using **ReportLab**.

---

## 🛠️ Technology Stack

### Programming Language

* Python

### Backend

* Flask

### Computer Vision

* OpenCV
* NumPy
* Pillow

### Data Processing

* Pandas

### Report Generation

* ReportLab

### Frontend

* HTML
* CSS
* JavaScript

---

## 📂 Project Structure

```text
AI-Powered-Skin-Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── datasets/
│   └── products.csv
│
├── models/
│
├── static/
│   ├── css/
│   ├── js/
│   ├── uploads/
│   ├── results/
│   └── reports/
│
├── templates/
│   ├── index.html
│   ├── analyze.html
│   ├── result.html
│   └── ...
│
└── utils/
    ├── __init__.py
    ├── validation.py
    ├── face_detection.py
    ├── preprocessing.py
    ├── skin_analysis.py
    ├── scoring.py
    ├── recommendation.py
    └── report.py
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Powered-Skin-Analyzer.git
```

### 2. Navigate to the project

```bash
cd AI-Powered-Skin-Analyzer
```

### 3. Create a virtual environment

Windows:

```bash
python -m venv venv
```

### 4. Activate the virtual environment

PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Command Prompt:

```cmd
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

### 7. Open the application

Visit:

```text
http://127.0.0.1:5000
```

---

## 🖥️ Application Screenshots

### 🏠 Home Page

Add your screenshot here:

```markdown
![Home Page](screenshots/home.png)
```

### 📷 Image Upload

```markdown
![Image Upload](screenshots/upload.png)
```

### 📊 Analysis Results

```markdown
![Analysis Results](screenshots/results.png)
```

### 💄 Recommendations

```markdown
![Recommendations](screenshots/recommendations.png)
```

### 📄 PDF Report

```markdown
![PDF Report](screenshots/report.png)
```

---

## 🔐 Image Privacy

Uploaded images are processed for analysis and should not be committed to the GitHub repository.

Generated/uploaded files should be excluded using `.gitignore`.

Example:

```gitignore
static/uploads/*
static/results/*
static/reports/*
```

---

## ⚠️ Disclaimer

This project is intended for **educational and demonstration purposes**.

The analysis results are computer-vision-based estimates and should not be considered medical diagnoses or professional dermatological advice.

Users should consult a qualified dermatologist or healthcare professional for medical concerns.

---

## 🚀 Future Enhancements

The project can be further improved by integrating:

* 🤖 Deep learning-based skin condition classification
* 🧠 CNN-based facial skin analysis
* 🎯 More robust skin-condition datasets
* 📈 Model performance evaluation
* 🔍 Explainable AI techniques
* 👤 User accounts and analysis history
* ☁️ Cloud deployment
* 📱 Mobile-friendly optimization
* 🛍️ Advanced personalized product ranking
* 🌍 Multi-language support
* 🔒 Improved privacy and secure image processing

---

## 📚 Learning Outcomes

This project provided practical experience in:

* Python programming
* Flask web development
* Computer vision
* Image processing
* Face detection
* Data processing
* Recommendation systems
* PDF report generation
* Frontend and backend integration
* Building an end-to-end software application

---

## 👩‍💻 Author

**Mohitha Sri K**

Aspiring Data Analyst | Python | Data Science | Machine Learning | Computer Vision

---

## 📜 License

This project is licensed under the **MIT License**.

See the `LICENSE` file for details.
# AI-Powered-Skin-Analyzer
AI-powered web application for facial skin analysis, skin condition assessment, personalized skincare recommendations, and report generation.
