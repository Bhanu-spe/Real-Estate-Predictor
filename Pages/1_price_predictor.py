import streamlit as st

import numpy as np
import pandas as pd
import pickle

st.set_page_config(page_title="Price Predictor", page_icon="📈")

with open('all_df.pkl','rb') as file:
    df=pickle.load(file)


with open('all_pipeline.pkl','rb') as file:
    pipeline=pickle.load(file)



st.header('Enter your inputs')
#property type

property=st.selectbox('PROPERTY_TYPE',df['PROPERTY_TYPE'].unique().tolist())

#bedroom
bedroom=float(st.selectbox('BEDROOM-NUM',sorted(df['BEDROOM_NUM'].unique().tolist())))

#city
city=st.selectbox('CITY',sorted(df['CITY'].unique().tolist()))

#balcony
balcony=int(st.selectbox('BALCONY-NUM',sorted(df['BALCONY_NUM'].unique().tolist())))


#furnish
furnish=st.selectbox('furnish-type',df['FURNISH'].unique().tolist())

#age
age=st.selectbox('age of house',df['AGE'].unique().tolist())

#area
area=float(st.number_input('area in sq.ft'))

#total_landmark_count
landmark_count=st.selectbox('LANDMARK_COUNT',sorted(df['TOTAL_LANDMARK_COUNT'].unique().tolist()))

#location
location=st.selectbox('location',sorted(df['location'].unique().tolist()))

#luxury
luxury=st.selectbox('luxury',df['luxury'].unique().tolist())

#floortype
floortype=st.selectbox('floortype',df['floor_type'].unique().tolist())

if st.button('predict'):
    data = [
        [property,city, bedroom, furnish, age, area,landmark_count,balcony,location,luxury,floortype]]
    columns = ['PROPERTY_TYPE','CITY', 'BEDROOM_NUM', 'FURNISH',
       'AGE', 'AREA','TOTAL_LANDMARK_COUNT','BALCONY_NUM','location', 'luxury',
       'floor_type']
    # Convert to DataFrame
    one_df = pd.DataFrame(data, columns=columns)

    pred=np.expm1(pipeline.predict(one_df))[0]
    low=pred-22
    high=pred+22

    st.text("The price of the property is between {}lacs and {}lacs".format(round(low),round(high)))

    print(pred)





