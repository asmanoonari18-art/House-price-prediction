import streamlit as st
import joblib
import numpy as np

model = joblib.load("MODEL.pkl")

st.title("House Price Prediction")

Area = st.number_input('Area',min_value=0)
Bedrooms = st.number_input('Bedrooms',min_value=0)
Bathrooms = st.number_input('Bathrooms',min_value=0)
Floors = st.number_input('Floors',min_value=0)
YearBuilt = st.number_input('Year Built',min_value=0)
Garage = st.selectbox('Garage',[0,1])

Location = st.selectbox('Locatoin',['Downtown','Suburban','Urban'])

Condition = st.selectbox('Condition',['Excellent','Good','Fair'])

location = {
    'Downtown':0,
    'Suburban':1,
    'Urban':2
}
condition = {
    'Excellent':0,
    'Good':1,
    'Fair':2
}

Location = location[Location]
Condition = condition[Condition]
if st.button('predict'):
    data = np.array([[Area,Bedrooms,Bathrooms,
        Floors,YearBuilt,Garage,Location,Condition]])
prediction = model.predict(data)
st.success(f'Predicted House Price: ${prediction[0]:,.2f}')



