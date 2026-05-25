AI Root Cause Prediction for Software Bugs

A full-stack AI-powered dashboard that predicts the likelihood of software bugs using Machine Learning.

This project combines a trained Random Forest model with a Flask API backend and a React frontend dashboard to simulate a real-world AI QA system used in software quality assurance environments.



🚀 Features
Predicts whether a software module is likely to contain bugs
Calculates bug risk probability
Displays top risk factors using feature importance
REST API built with Flask
Interactive frontend dashboard built with React
Machine Learning model trained using Random Forest
End-to-end full-stack AI workflow


🧠 Technologies Used
Machine Learning
Python
Pandas
NumPy
Scikit-learn
Random Forest Classifier
Backend
Flask
Flask-CORS
Pickle
Frontend
React.js
JavaScript
HTML/CSS


📊 Model Workflow
Load and preprocess dataset
Split data into training/testing sets
Train Random Forest model
Evaluate model performance
Extract feature importance
Save trained model using Pickle
Serve predictions through Flask API
Connect frontend dashboard to backend API




📈 Example API Response
{
  "prediction": "Bug Likely",
  "risk_probability": 89.0,
  "top_risk_factors": [
    {
      "feature": "Glucose",
      "importance": 0.25
    }
  ]
}


🖥️ Project Structure
AI Root Cause Prediction for Software Bugs/
│
├── backend/
│   ├── app.py
│
├── frontend/
│   ├── src/
│
├── model/
│   ├── model.pkl
│   ├── feature_importance.pkl
│   └── feature_names.pkl
│
├── dataset.csv



▶️ How to Run
Backend
cd backend
python app.py

Runs on:

http://127.0.0.1:5000
Frontend
cd frontend
npm start

Runs on:

http://localhost:3000



🎯 Future Improvements
Add SHAP explainability
Deploy using Docker
Add authentication system
Store prediction history
Improve UI/UX dashboard
Add real software metrics dataset



👩‍💻 Author

Developed as an AI + Software Quality Assurance project focused on integrating Machine Learning into software testing workflows.
