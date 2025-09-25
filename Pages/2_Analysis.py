import streamlit as st
import pandas as pd
import pickle
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import ast
import seaborn as sns

st.set_page_config(page_title="REAL_ESTATE_ANALYSIS", page_icon="🌍")

df=pd.read_csv('data_viz.csv')
new_df=pickle.load(open('all_new_df.pkl','rb'))
st.dataframe(new_df)

### MAP VISUALIZATION
st.header('MAP VISULAIZATION')

#city

city=st.selectbox('city',options=new_df['CITY'].unique().tolist())
group_df=new_df[(new_df['location']!='other')&(new_df['CITY']==city)].groupby('location').median(numeric_only=True)[['PRICE_SQFT','AREA','PRICE','LATITUDE','LONGITUDE']]

fig = px.scatter_map(group_df, lat="LATITUDE", lon="LONGITUDE",     color="PRICE_SQFT", size="AREA",
                  color_continuous_scale=px.colors.cyclical.IceFire, zoom=10,
                    map_style='open-street-map',width=1200,height=700,
                     hover_name=group_df.index)
st.plotly_chart(fig,use_container_width=True)


### WORDCLOUD
st.header('WORDCLOUD')
def mains(sectors):
    temp=[]
    for sector in sectors:
        for item in new_df[new_df['location']==sector]['AMENITIES'].dropna().apply(ast.literal_eval):
            temp.extend(item)
    text=' '.join(temp)
    return text



options=sorted(new_df['location'].unique().tolist())


# Multiselect
selected = st.multiselect(
    "Choose columns",
    options,
    default='Sector 62'

)

sectors=selected

feature_text=mains(sectors)
if len(sectors) != 0:

    plt.rcParams["font.family"] = "Arial"

    wordcloud = WordCloud(width=800, height=800,
                          background_color='white',
                          stopwords=set(['s']),  # Any stopwords you'd like to exclude
                          min_font_size=10).generate(feature_text)

    fig1, ax = plt.subplots(figsize=(8, 12), facecolor=None)
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis("off")
    plt.tight_layout(pad=0)
    # plt.show()

    st.pyplot(fig1)



else:
    st.text('Please select atleast one option')

st.header('AREA VS PRICE ANALYSIS')
property_type=st.selectbox('select type of property',options=sorted(new_df['PROPERTY_TYPE'].unique().tolist() +['all']))

if property_type!= 'all':
    fig2 = px.scatter(new_df[new_df['PROPERTY_TYPE']==property_type], x='AREA', y='PRICE', color='BEDROOM_NUM')
    st.plotly_chart(fig2, use_container_width=True)
else:

    fig2=px.scatter(new_df,x='AREA',y='PRICE',color='BEDROOM_NUM')
    st.plotly_chart(fig2,use_container_width=True)

st.header('BHK DISTRIBUTION')
selected_sector=st.selectbox('select an option:',options=sorted(new_df['location'].unique().tolist()+['all']))

if selected_sector !='all':
    fig3 = px.pie(new_df[new_df['location']==selected_sector], names='BEDROOM_NUM')
    st.plotly_chart(fig3,use_container_width=True)
else:
    fig3 = px.pie(new_df, names='BEDROOM_NUM')
    st.plotly_chart(fig3,use_container_width=True)

st.header('SIDE BY SIDE BHK PRICE COMPARISION')
selected_sector1=st.selectbox('select an option :',options=sorted(new_df['location'].unique().tolist()+['all']))


temp_df=new_df[new_df['BEDROOM_NUM']<=4]
if selected_sector1 != 'all':
    fig4 =px.box(temp_df[temp_df['location']== selected_sector1], x='BEDROOM_NUM',y='PRICE')
else:
    fig4 = px.box(temp_df, x='BEDROOM_NUM',y='PRICE')
st.plotly_chart(fig4,use_container_width=True)

st.header('PROPERTY_TYPE VS PRICE ANALYSIS')



fig5=plt.figure(figsize=(12, 8))
selected_area = st.selectbox('Select the area:',options=sorted(new_df['location'].unique().tolist()+['all']))
if selected_area =='all':
    for property in new_df['PROPERTY_TYPE'].unique():
        prop_df = new_df[new_df['PROPERTY_TYPE'] == property]

        sns.kdeplot(prop_df,x='PRICE',label=property, multiple='stack')

else:


    for property in new_df['PROPERTY_TYPE'].unique():
        prop_df = new_df[new_df['PROPERTY_TYPE'] == property]

        sns.kdeplot(prop_df[prop_df['location'] == selected_area],x='PRICE',label=property, multiple='stack')
plt.legend()
st.pyplot(fig5)