import streamlit as st
import requests 

# Title and description 
st.title("Titanic survival's passenger predictor")
st.subheader("Fill the input fields in order to know the prediction")

# Input fields
pclass = st.selectbox('Ticket class: 1=High, 2=Medium, 3=Low', ['1','2','3'])
sex = st.selectbox('Sex', ['male', 'female'])
age = st.number_input('Age', min_value=0, max_value=150)
SibSp = st.number_input('Number of siblings / spouses aboard Titanic')
Parch = st.number_input('Number of parents / children aboard Titanic')
Fare = st.number_input('Fare in dollars')
Embarked = st.selectbox('Port of embarkment: S=Southampton, Q=Queenstown, C=Cherbourg', ['S', 'Q', 'C'])
 


# API URL 
api_url = "http://localhost:8000/predict"
    
if st.button("Predict passenger"): 
    
    with st.spinner("Predicting passenger's survival... "):
    
        input_data = {
            "Pclass": pclass, 
            "Sex": sex,
            "Age":age,
            "SibSp": SibSp, 
            "Parch": Parch, 
            "Fare": Fare, 
            "Embarked": Embarked
        }
    
        try: 
            response = requests.post(api_url, json=input_data)
            print(response.json()['Prediction results'])
            if response.status_code == 200 and response.json()['Prediction results'] == 'Survive': 
                result = response.json()
                st.success(f"Passenger prediction: {result['Prediction results']}")
            elif response.status_code == 200 and response.json()['Prediction results'] == "Didn't survive":
                result = response.json()
                st.error(f"Passenger prediction: {result['Prediction results']}")
            else: 
                st.error("Something went wrong")
        except requests.exceptions.RequestException as e: 
            print(e)
        