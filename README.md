# 🚢 Titanic Survival Predictor

This project is an end-to-end Machine Learning application that predicts whether a passenger would have survived the Titanic shipwreck based on demographic and travel data. 
The system features a decoupled architecture with a **FastAPI** backend to serve the model and a **Streamlit** frontend for an interactive user experience.

## 📂 Project Structure

* **`fastapi-ml-model.ipynb`**: Jupyter Notebook containing Exploratory Data Analysis (EDA), data cleaning, and model training using **Scikit-Learn**.
* **`app.py`**: The **FastAPI** application that handles prediction requests via a REST API using a Pydantic model for validation.
* **`frontend.py`**: The **Streamlit** interface that collects user input and communicates with the API.
* **`model/titanic_full_pipeline.pkl`**: A serialized Scikit-Learn Pipeline containing the pre-processing steps and the trained Random Forest model.
* **`requirements.txt`**: List of Python dependencies required to run the project.

## 🛠️ Technologies Used

* **Python 3.13**
* **Machine Learning**: Scikit-Learn, Pandas, NumPy, Joblib
* **Backend API**: FastAPI, Uvicorn, Pydantic 
* **Frontend**: Streamlit, Requests

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd titanic-predictor
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On Linux/Mac:
   source venv/bin/activate 
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

## 🖥️ Running the Application
Both the backend and frontend must be running simultaneously.

1. **Start the Backend (API)**
Run the following command from the project root:

  ```bash
  uvicorn app:app --reload
  ```

The API will be available at http://localhost:8000. You can view the interactive documentation (Swagger UI) at http://localhost:8000/docs.

2. **Start the Frontend (UI)**
Open a new terminal, activate the environment, and run:

  ```bash
  streamlit run frontend.py
  ```

The interface will open in your browser, typically at http://localhost:8501.


## 🧠 Model Details
The prediction engine uses a Random Forest Classifier wrapped in a Scikit-Learn Pipeline.

- **Preprocessing:** Includes median imputation for Age, mode imputation for Embarked, and One-Hot Encoding for categorical features (Sex, Embarked).
- **Feature Engineering:** A FamilySize feature is automatically calculated by combining siblings, spouses, parents, and children (SibSp + Parch + 1).   
- **Performance:** The model achieved an accuracy score of approximately 77% on the validation set.


## 📊 API Input Format
The API endpoint /predict expects a JSON POST request in the following format:

```json 
{
  "Pclass": 3,
  "Sex": "male",
  "Age": 25.0,
  "SibSp": 1,
  "Parch": 0,
  "Fare": 7.25,
  "Embarked": "S"
}
```


