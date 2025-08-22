import streamlit as st

import numpy as np
import pandas as pd
import pickle

st.set_page_config(page_title="Price Predictor", page_icon="📈")

with open('df.pkl','rb') as file:
    df=pickle.load(file)


with open('pipeline.pkl','rb') as file:
    pipeline=pickle.load(file)



st.header('Enter your inputs')
#property type

property=st.selectbox('PROPERTY_TYPE',df['PROPERTY_TYPE'].unique().tolist())

#bedroom
bedroom=float(st.selectbox('BEDROOM-NUM',sorted(df['BEDROOM_NUM'].unique().tolist())))

#balcony
balcony=float(st.selectbox('BALCONY-NUM',sorted(df['BALCONY_NUM'].unique().tolist())))

#bathroom
bathroom=int(st.selectbox('BATHROOM-NUM',sorted(df['BATHROOM_NUM'].unique().tolist())))


#furnish
furnish=st.selectbox('furnish-type',df['FURNISH'].unique().tolist())

#age
age=st.selectbox('age of house',df['AGE'].unique().tolist())

#area
area=float(st.number_input('area in sq.ft'))

#sector
sector=st.selectbox('Sector',sorted(df['LOCALITY_WO_CITY'].unique().tolist()))

#luxury
luxury=st.selectbox('luxury',df['luxury'].unique().tolist())

#floortype
floortype=st.selectbox('floortype',df['floor_type'].unique().tolist())

if st.button('predict'):
    data = [
        [property, bedroom, bathroom, balcony, furnish, age, area,sector,luxury,floortype]]
    columns = ['PROPERTY_TYPE', 'BEDROOM_NUM', 'BATHROOM_NUM', 'BALCONY_NUM', 'FURNISH',
               'AGE', 'AREA', 'LOCALITY_WO_CITY', 'luxury',
               'floor_type']
    # Convert to DataFrame
    one_df = pd.DataFrame(data, columns=columns)

    pred=np.expm1(pipeline.predict(one_df))[0]
    low=pred-24
    high=pred+24

    st.text("The price of the property is between {}lacs and {}lacs".format(round(low),round(high)))

    print(pred)





