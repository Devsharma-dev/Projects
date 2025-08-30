from fastapi import FastAPI, Request, UploadFile, Form, File
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import pandas as pd
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier  
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler


app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static", check_dir=False), name="static")

df = None
model = None
label_encoders = {}  # key: column name, value: LabelEncoder object
selected_features = []
target_column = ""

model = None
encoders = {}  # ← this is the key part
columns = []
encoders = {}  # ← this is the key part
columns = []
target_encoder = None  # ← add this globally at the top


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/upload", response_class=HTMLResponse)
async def upload(request: Request, file: UploadFile = File(...)):
    global df
    df = pd.read_csv(file.file)
    return templates.TemplateResponse("index.html", {
        "request": request,
        "columns": df.columns.tolist()
    })


@app.post("/train", response_class=HTMLResponse)
async def train(request: Request,
                algorithm: str = Form(...),
                target: str = Form(...)):
    global df, model, selected_features, target_column, target_encoder

    if df is None:
        return templates.TemplateResponse("index.html", {"request": request, "error": "No dataset uploaded"})

    df = df.copy()
    encoders.clear()
    target_encoder = None

    # Encode features (only non-numeric)
    for col in df.columns:
        if col == target:
            continue  # Skip target column
        try:
            df[col] = pd.to_numeric(df[col])
        except ValueError:
            le = LabelEncoder()
            df[col] = le.fit_transform(df[col].astype(str).str.strip().str.lower())
            encoders[col] = le

    # Encode target column if needed
    y = df[target]
    if y.dtype == 'object' or y.dtype.name == 'category':
        target_encoder = LabelEncoder()
        df[target] = target_encoder.fit_transform(y)

    X = df.drop(target, axis=1)
    y = df[target]

    selected_features = X.columns.tolist()
    target_column = target

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    if algorithm == "RandomForest":
        model = Pipeline([
            ("imputer", SimpleImputer(strategy="mean")),
            ("model", RandomForestClassifier())
    ])
    elif algorithm == "LogisticRegression":
        model = Pipeline([
            ("imputer", SimpleImputer(strategy="mean")),
            ("scaler", StandardScaler()),
            ("model", LogisticRegression(max_iter=1000))
    ])
    elif algorithm == "KNN":
        model = Pipeline([
            ("imputer", SimpleImputer(strategy="mean")),
            ("scaler", StandardScaler()),
            ("model", KNeighborsClassifier())
    ])
    else:
        return templates.TemplateResponse("index.html", {
            "request": request,
            "error": "Invalid algorithm"
    })

    model.fit(X_train, y_train)

    return templates.TemplateResponse("result.html", {
        "request": request,
        "message": f"{algorithm} model trained successfully."
    })

@app.get("/predict", response_class=HTMLResponse)
def predict_form(request: Request):
    if not model or not selected_features:
        return templates.TemplateResponse("result.html", {"request": request, "message": "Train a model first."})
    return templates.TemplateResponse("predict.html", {
        "request": request,
        "features": selected_features
    })

@app.post("/predict", response_class=HTMLResponse)
async def make_prediction(request: Request):
    form = await request.form()

    try:
        input_data = []

        for feature in selected_features:
            value = form[feature].strip().lower()

            if feature in encoders:
                try:
                    value = encoders[feature].transform([value])[0]
                except ValueError:
                    raise ValueError(f"Unknown category for '{feature}': '{value}'")
            else:
                try:
                    value = float(value)
                except ValueError:
                    raise ValueError(f"Expected numeric value for '{feature}', but got: '{value}'")

            input_data.append(value)

        prediction = model.predict([input_data])[0]

        # 🔁 Decode class if target was encoded
        if target_encoder:
            prediction = target_encoder.inverse_transform([prediction])[0]

        return templates.TemplateResponse("result.html", {
            "request": request,
            "message": f"The predicted class is: {prediction}"
        })

    except Exception as e:
        return templates.TemplateResponse("result.html", {
            "request": request,
            "message": f"Prediction failed: {str(e)}"
        })
