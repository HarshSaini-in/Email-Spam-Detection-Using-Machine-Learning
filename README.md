# Email Spam Detection Using Machine Learning

A web-based email spam detection application that classifies email text
as **Spam** or **Ham (Not Spam)** using a Machine Learning model.

The project uses **TF-IDF** to convert email text into numerical
features and a **K-Nearest Neighbors (KNN)** classifier to make
predictions. A Flask backend connects the trained model to a simple
HTML/CSS interface.

Demo link :- https://email-spam-detection-using-machine-learning-gyjw-dka1chevv.vercel.app

## Features

-   Enter email text and check whether it is Spam or Ham.
-   Text preprocessing and feature extraction using TF-IDF.
-   Classification using the K-Nearest Neighbors (KNN) algorithm.
-   Simple web interface built with HTML and CSS.
-   Model and vectorizer loaded from saved `.pkl` files.

## Technologies Used

-   Python
-   Flask
-   Scikit-learn
-   Pandas
-   TF-IDF Vectorizer
-   K-Nearest Neighbors (KNN)
-   HTML and CSS
-   Joblib

## Project Structure

``` text
Email-Spam-Detection/
│
├── app.py
├── requirements.txt
│
├── models/
│   ├── spam_classifier.pkl
│   └── tfidf_vectorizer.pkl
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## Machine Learning Workflow

1.  Load the Enron Spam dataset.
2.  Remove rows with missing email messages or labels.
3.  Separate the email messages (`Message`) and labels (`Spam/Ham`).
4.  Split the dataset into training and testing sets.
5.  Convert email text into TF-IDF features.
6.  Train a KNN classifier with `n_neighbors=3` and cosine distance.
7.  Evaluate the model on the test set.
8.  Save the trained classifier and TF-IDF vectorizer using Joblib.
9.  Load both saved files in Flask and predict from the website.

## Model Performance

The test run reported an accuracy of **96.67%**.

> Note: This is the accuracy from the reported train/test split. Results
> can vary depending on the dataset, preprocessing, and split.

For a more complete evaluation, also review precision, recall, F1-score,
and the confusion matrix.

## Dataset

The project uses the Enron Spam dataset:

-   [Enron Spam Dataset
    repository](https://github.com/MWiechmann/enron_spam_data)

## Run Locally

### 1. Clone your project repository

``` bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Email-Spam-Detection
```

Replace `<YOUR_GITHUB_REPOSITORY_URL>` with your GitHub repository URL.

### 2. Create and activate a virtual environment (recommended)

**Windows PowerShell:**

``` powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Start the Flask application

``` bash
python app.py
```

### 5. Open the website

Visit this address in your browser:

``` text
http://127.0.0.1:5000
```
``` text
https://email-spam-detection-using-machine-learning-gyjw-dka1chevv.vercel.app
```

Paste an email message into the text box and submit it to see the
prediction.

## Requirements

Create a `requirements.txt` file containing the packages used by the
application, for example:

``` text
Flask
joblib
scikit-learn
```

Use compatible package versions for the environment in which the `.pkl`
model and vectorizer were trained.

## Important

-   Keep `spam_classifier.pkl` and `tfidf_vectorizer.pkl` inside the
    `models/` directory.
-   The model and vectorizer must be loaded from the same training
    setup.
-   Do not upload private emails or sensitive personal information to a
    public demo.
-   If you deploy the app, configure the hosting platform to install
    dependencies and start the Flask app.

## Future Improvements

-   Compare KNN with other classification algorithms.
-   Add detailed precision, recall, and F1-score reporting.
-   Improve the user interface and show prediction confidence where
    appropriate.
-   Deploy the application so it can be accessed online.

## Author

**Harsh Saini**

B.Tech CSE (AI & ML) Student

------------------------------------------------------------------------

If you find this project useful, consider giving the repository a star.
