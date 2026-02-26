import joblib 
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from typing import Literal, Annotated
import pandas as pd
from pydantic import BaseModel, Field, computed_field

# Import the model 
with open(r'C:\Users\admin.mea\Desktop\Research\FastAPI-Tutorials\model\titanic_full_pipeline.pkl', 'rb') as f: 
    model = joblib.load(f)
    
app = FastAPI()


# Create a Pydantic model to validate incoming data
class UserInput(BaseModel): 
    
    Pclass: Annotated[int, Field(..., description="Ticket class - 1=1st, 2=2nd, 3=3rd")]
    Sex: Annotated[Literal['male', 'female'], Field(..., description="Sex of the passenger")]
    Age: Annotated[float, Field(..., description="Age of the user")]
    SibSp: Annotated[int, Field(..., description="# of siblings/ spouses aboard Titanic")]
    Parch: Annotated[int, Field(..., description="# of parents/children aboard Titanic")]
    Fare: Annotated[float, Field(..., description="Fare in $")] 
    Embarked: Annotated[Literal['S', 'C', 'Q'], Field(..., description='S=Southampton , Q=QueensTown , C=Cherbourg')]

    @computed_field
    @property
    def FamilySize(self) -> float: 
        return self.SibSp + self.Parch + 1

@app.post('/predict')
def predict_premium(data: UserInput): 
    
    # 1. Transform the pydantic model to DataFrame
    raw_df = pd.DataFrame([{
        'Pclass':data.Pclass,
        'Sex':data.Sex,
        'Age':data.Age,
        'FamilySize':data.FamilySize,
        'Fare':data.Fare,
        'Embarked':data.Embarked,
    }]) 

    # 2. Prediction
    prediction = model.predict(raw_df)[0]
    
    res = "Survive" if int(prediction) == 1 else "Didn't survive"
    return JSONResponse(status_code = 200, content= {"Prediction results": res})


