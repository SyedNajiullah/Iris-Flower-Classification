# 🌹 Iris Flower Classification

This repository implements a machine learning model to classify Iris flowers into three species (Setosa, Versicolor, Virginica) using their sepal and petal measurements.

## 📊 Dataset

The project uses the classic Iris dataset, which contains 150 samples with the following features:

- Sepal length
- Sepal width
- Petal length
- Petal width
- Target label: Iris-Setosa, Iris-Versicolor, or Iris-Virginica

You can obtain the dataset from common machine learning sources such as Kaggle or scikit-learn’s built-in datasets.

## 📂 Project Structure

- `data/` – Dataset file(s) (e.g., `iris.csv`)
- `app.py` – Contains all the routes
- `model/` – Saved trained model
- `schema/` – Contains user input valdation using Pydantic
- `requirements.txt` – Contains all the libraries with their versions to run the repository 
- `train.py` – Contains loading of model and dataset, spliting it into X, Y chunks and then spliting it into X_train, X_test, y_train, y_test chunks
- `README.md` – Project documentation

## ⛏️ Requirements

Run the following command

```bash
pip install -r requirements.txt
```

## 🐟 How to Run

1. Clone the repository and run using the FasiAPI command:

1.2 - Run the following command 
```bash
git clone https://github.com/SyedNajiullah/Iris-Flower-Classification.git
cd Iris-Flower-Classification
```
1.3 - Run the following command 

```bash
uvicorn app:app --reload
```
Click on the given url.

2. Run using the Docker image:

    2.1 - Go to https://hub.docker.com/r/1649123/iris-classifier <br>
    2.2 - Pull the image usng the command or the pull button on docker desktop <br>
    2.3 - Run the image using the run command or run button on docker desktop <br>
    2.4 - Give port number example 8080, or 8000 <br>
    2.5 - Click on the url given by docker replace https://0.0.0.0:8000 with **https://localhost:8000** if port selected is 8000 <br>

## Model Summary

- The model used in this project is Random Forest because it gave **100 percent accuracy**. Some other models were also considered such as logictic regression, Support vector machine, and Decision trees but none of them were giving good results when compared with Random forest.

