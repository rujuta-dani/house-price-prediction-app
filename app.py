import streamlit as st
import pickle
import numpy as np

# Load model
data = pickle.load(open('house_model.pkl', 'rb'))
model = data['model']
features = data['features']

st.title("House Price Prediction App")

st.write("Enter house details:")

# Inputs
bedrooms = st.number_input("Number of Bedrooms", min_value=0)
bathrooms = st.number_input("Number of Bathrooms", min_value=0)
living_area = st.number_input("Living Area (sq ft)")
lot_area = st.number_input("Lot Area")
floors = st.number_input("Number of Floors", min_value=0)
waterfront = st.selectbox("Waterfront Present", [0, 1])
views = st.number_input("Number of Views", min_value=0)
condition = st.slider("Condition of House (1-5)", 1, 5)
grade = st.number_input("Grade of House")
area_no_basement = st.number_input("Area excluding Basement")
basement_area = st.number_input("Basement Area")
built_year = st.number_input("Built Year")
renovation_year = st.number_input("Renovation Year (0 if none)", min_value=0)
latitude = st.number_input("Latitude")
longitude = st.number_input("Longitude")
schools = st.number_input("Number of Schools Nearby")
airport_dist = st.number_input("Distance from Airport")

# Prediction
if st.button("Predict Price"):

    # Create dictionary (must match notebook column names EXACTLY)
    input_dict = {
        'number of bedrooms': bedrooms,
        'number of bathrooms': bathrooms,
        'living area': living_area,
        'lot area': lot_area,
        'number of floors': floors,
        'waterfront present': waterfront,
        'number of views': views,
        'condition of the house': condition,
        'grade of the house': grade,
        'Area of the house(excluding basement)': area_no_basement,
        'Area of the basement': basement_area,
        'Built Year': built_year,
        'Renovation Year': renovation_year,
        'Lattitude': latitude,
        'Longitude': longitude,
        'Number of schools nearby': schools,
        'Distance from the airport': airport_dist
    }

    try:
        # Align input with training features
        input_data = [input_dict[feature] for feature in features]
        input_array = np.array([input_data])

        # Prediction (log transform used in notebook)
        log_pred = model.predict(input_array)
        prediction = np.exp(log_pred)

        # Convert USD → INR
        price_inr = prediction[0] * 83

        # Convert to Crores
        price_crore = price_inr / 10000000

        st.success(f"Estimated Price: ₹{round(price_crore, 2)} Crore")

    except Exception as e:
        st.error(f"Error: {e}")