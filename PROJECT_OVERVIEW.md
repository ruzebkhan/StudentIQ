# StudentIQ --- Project Overview

## 1. Introduction

StudentIQ is a machine-learning-based student performance prediction
system. It uses selected academic and lifestyle-related inputs to
estimate a student's final examination score and presents the result
through a simple interactive web application.

The project demonstrates how data science and machine learning can be
applied to educational data to support academic awareness and planning.

## 2. Problem Statement

Students and educators may find it difficult to understand how factors
such as study time, attendance, previous academic results, and sleep
habits relate to expected academic performance. StudentIQ provides an
experimental, data-driven estimate using these input factors.

## 3. Project Objectives

-   Build a simple interface for entering student-related information.
-   Train a regression model using a structured dataset.
-   Estimate a student's final score from the supplied input values.
-   Present the prediction in a clear and understandable format.
-   Demonstrate a basic end-to-end machine learning workflow.

## 4. Key Features

-   **Interactive web interface:** Built with Streamlit.
-   **Student input form:** Accepts daily study hours, attendance
    percentage, previous exam score, and daily sleep hours.
-   **Machine learning prediction:** Uses a trained Random Forest
    Regressor to estimate the final score.
-   **Result visualization:** Displays the predicted score, a progress
    indicator, and a simple performance message.
-   **Model persistence:** Saves the trained model as
    `student_model.pkl` for use by the application.

## 5. Technology Stack

  Technology                Purpose
  ------------------------- ------------------------------------------------
  Python                    Core programming language
  Streamlit                 Interactive web application
  Pandas                    Dataset handling and input preparation
  NumPy                     Numerical computing dependency
  Scikit-learn              Model training, data splitting, and evaluation
  Random Forest Regressor   Final-score prediction algorithm
  Pickle                    Saving and loading the trained model

## 6. Input Features and Target

The model uses the following input features:

-   `study_hours` --- daily study hours
-   `attendance` --- attendance percentage
-   `previous_score` --- previous examination score
-   `sleep_hours` --- daily sleep hours

The target column is `final_score`, which the model learns to estimate
from the input features.

## 7. How the System Works

1.  The training script loads the data from `dataset.csv`.
2.  The dataset is divided into training and testing subsets.
3.  A Random Forest Regressor with 100 estimators is trained on the
    training data.
4.  The model is evaluated using Mean Absolute Error (MAE).
5.  The trained model is saved to `student_model.pkl`.
6.  The Streamlit application loads the saved model and accepts student
    inputs.
7.  The model predicts an estimated final score, which the application
    displays.

## 8. Run Locally

### Install dependencies

``` bash
pip install -r requirements.txt
```

### Train the model

``` bash
python model.py
```

This generates the `student_model.pkl` file from `dataset.csv`.

### Launch the application

``` bash
streamlit run app.py
```

Open the local URL shown in the terminal to use StudentIQ.

## 9. Project Structure

``` text
StudentIQ/
├── app.py
├── model.py
├── dataset.csv
├── student_model.pkl
├── requirements.txt
├── README.md
└── PROJECT_OVERVIEW.md
```

## 10. Future Scope

-   Add visual analytics to explore relationships between input factors
    and predicted scores.
-   Improve model evaluation with additional metrics and validation
    techniques.
-   Expand and document the dataset to support more reliable
    experimentation.
-   Add prediction history and downloadable reports.
-   Explore additional models and compare their performance.

## 11. Responsible Use

StudentIQ is an educational demonstration project. Its output is an
estimate based on the available dataset and model; it is not a
guaranteed examination result or a measure of a student's ability.
Predictions should not be used as the sole basis for academic decisions.

------------------------------------------------------------------------

**Project:** StudentIQ\
**Category:** Machine Learning \| Education Technology\
**Primary Algorithm:** Random Forest Regression
