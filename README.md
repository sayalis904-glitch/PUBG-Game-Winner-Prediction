PUBG Game Winner Prediction

Project Overview

This project uses Machine Learning regression algorithms to predict the final placement percentage of PUBG players based on their in-game performance statistics.

Objectives

- Analyze PUBG player performance data.
- Perform Exploratory Data Analysis (EDA).
- Clean and preprocess the dataset.
- Train and evaluate multiple Machine Learning models.
- Fine-tune the best-performing model.
- Deploy the prediction model using Streamlit.

Dataset

The project uses a PUBG gameplay dataset containing approximately 4.4 million records and 29 columns.

Target Variable: "winPlacePerc"

Note: The dataset is not included in this repository because of its large size.

Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook

Machine Learning Algorithms

1. Ridge Regression
2. Decision Tree Regressor
3. Random Forest Regressor
4. Gradient Boosting Regressor

Model Performance

The tuned Random Forest model achieved the following results:

- MAE: 0.061687
- MSE: 0.007632
- RMSE: 0.087359
- R² Score: 91.92%

Project Structure

PUBG-Game-Winner-Prediction/
│
├── PUBG_Game_Winner_Prediction.ipynb
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── model/
    └── pubg_game_winner_model.pkl


How to Run the Project

1. Install Required Libraries

pip install -r requirements.txt

2. Run Streamlit Application

streamlit run app.py

Deployment

The Machine Learning model is deployed using Streamlit to provide an interactive interface for predicting PUBG player placement percentage.

Conclusion

This project demonstrates the application of Machine Learning techniques for analyzing PUBG gameplay data and predicting final player placement percentage. The tuned Random Forest model achieved an R² score of 91.92%.

---

Project Type: Machine Learning | Data Science | Regression