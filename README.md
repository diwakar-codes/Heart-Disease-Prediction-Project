# Heart-Disease-Prediction-Project
This project demonstrates heart disease prediction by taking input features. In future more ML models will be included by increasing accuracy.

❤️ Heart Disease Prediction using Logistic Regression

📌 Overview

This project predicts the likelihood of heart disease using patient health parameters.
It uses Logistic Regression (LR) for classification and a Streamlit web app for interactive predictions.

⸻

🚀 Features
	•	Trains a Logistic Regression model on the Heart Disease dataset.
	•	Provides an easy-to-use Streamlit UI to input patient details.
	•	Predicts heart disease risk (Yes/No) with probability.
	•	Clean, interactive, and fast.

⸻

🧾 Dataset

The dataset used is the Cleveland Heart Disease dataset (UCI Repository / Kaggle).
Key features used in this project:
	•	age → Age in years
	•	sex → Sex (1 = Male, 0 = Female)
	•	cp → Chest pain type (0–3)
	•	trestbps → Resting blood pressure (mm Hg)
	•	chol → Serum cholesterol (mg/dl)
	•	fbs → Fasting blood sugar > 120 mg/dl (1 = true; 0 = false)
	•	restecg → Resting ECG results (0–2)
	•	thalach → Maximum heart rate achieved
	•	exang → Exercise induced angina (1 = yes; 0 = no)
	•	oldpeak → ST depression induced by exercise
	•	slope → Slope of the peak exercise ST segment
	•	ca → Number of major vessels (0–3) colored by fluoroscopy
	•	thal → Thalassemia (0 = normal, 1 = fixed defect, 2 = reversible defect, 3 = others)

Target:
	•	target → 1 = Heart Disease present, 0 = No Heart Disease

⸻

⚙️ Installation
	1.	Clone this repository:

git clone https://github.com/<your-username>/heart-disease-prediction.git
cd heart-disease-prediction


	2.	Install required dependencies:

pip install -r requirements.txt



⸻

🏋️‍♂️ Model Training

Run the training script to train and save the Logistic Regression model:

python train_model.py

This will generate a heart_disease_lr.pkl file (saved model).

⸻

🌐 Running the Streamlit App

Start the web app:

streamlit run app.py

Go to 👉 http://localhost:8501 in your browser.

⸻

🎮 Usage
	•	Enter patient details (age, sex, cholesterol, etc.).
	•	Click Predict.
	•	The app will display:
	•	✅ No Heart Disease risk OR
	•	⚠️ Heart Disease risk detected
	•	Also shows prediction probability.

⸻

📊 Example Screenshot

(Add a screenshot of your running Streamlit app here for better presentation)

⸻

🛠️ Tech Stack
	•	Python 3.8+
	•	Scikit-learn → Model training
	•	Pandas & NumPy → Data preprocessing
	•	Streamlit → Web app
	•	Joblib → Model saving/loading

⸻

✨ Future Improvements
	•	Add more ML algorithms (Random Forest, XGBoost).
	•	Deploy app on Streamlit Cloud / Heroku / AWS.
	•	Improve UI with charts and probability graphs.

⸻

👨‍💻 Author

Developed by Diwakar Singh ✨



