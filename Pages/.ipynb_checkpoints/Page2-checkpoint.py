import streamlit as st
import pandas as pd
import pickle
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import ast
import seaborn as sns

st.set_page_config(page_title="Mapping Demo", page_icon="🌍")

df=pd.read_csv('data_viz.csv')
new_df=pickle.load(open('new_df.pkl','rb'))


st.header('MAP VIZULAIZATION')
group_df=df.groupby('LOCALITY_WO_CITY').mean(numeric_only=True)[['PRICE_SQFT','AREA','PRICE','LATITUDE','LONGITUDE']]

fig = px.scatter_map(group_df, lat="LATITUDE", lon="LONGITUDE",     color="PRICE_SQFT", size="AREA",
                  color_continuous_scale=px.colors.cyclical.IceFire, zoom=10,
                    map_style='open-street-map',width=1200,height=700,
                     hover_name=group_df.index)
st.plotly_chart(fig,use_container_width=True)

st.header('WORDCLOUD')
def mains(sectors):
    temp=[]
    for sector in sectors:
        for item in new_df[new_df['LOCALITY_WO_CITY']==sector]['AMENITIES'].dropna().apply(ast.literal_eval):
            temp.extend(item)
    text=' '.join(temp)
    return text




# Initialize session state for the selected options if not already present
if 'selected_options' not in st.session_state:
    st.session_state['selected_options'] = []

# Create a checkbox to control "Select All"
select_all = st.checkbox("Select All", key="select_all_checkbox")

# If "Select All" is checked, set the multiselect's default to all options
if select_all:
    st.session_state['selected_options'] = sorted(new_df['LOCALITY_WO_CITY'].unique().tolist())
else:
    # If the multiselect key exists and select_all is unchecked, clear the multiselect
    if 'multiselect_key' in st.session_state and not select_all:
        st.session_state['selected_options'] = []

# Display the multiselect
sectors = st.multiselect(
    "Choose your options:",
    options=sorted(new_df['LOCALITY_WO_CITY'].unique().tolist()),
    default='Sector 62',
    key="multiselect_key" # Assign a key to manage in session state
)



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
property_type=st.selectbox('select type of property',options=sorted(df['PROPERTY_TYPE'].unique().tolist() +['all']))

if property_type!= 'all':
    fig2 = px.scatter(df[df['PROPERTY_TYPE']==property_type], x='AREA', y='PRICE', color='BEDROOM_NUM')
    st.plotly_chart(fig2, use_container_width=True)
else:

    fig2=px.scatter(df,x='AREA',y='PRICE',color='BEDROOM_NUM')
    st.plotly_chart(fig2,use_container_width=True)

st.header('BHK DISTRIBUTION')
selected_sector=st.selectbox('select an option:',options=sorted(df['LOCALITY_WO_CITY'].unique().tolist()+['all']))

if selected_sector !='all':
    fig3 = px.pie(df[df['LOCALITY_WO_CITY']==selected_sector], names='BEDROOM_NUM')
    st.plotly_chart(fig3,use_container_width=True)
else:
    fig3 = px.pie(df, names='BEDROOM_NUM')
    st.plotly_chart(fig3,use_container_width=True)

st.header('SIDE BY SIDE BHK PRICE COMPARISION')
selected_sector1=st.selectbox('select an option :',options=sorted(df['LOCALITY_WO_CITY'].unique().tolist()+['all']))


temp_df=df[df['BEDROOM_NUM']<=4]
if selected_sector1 != 'all':
    fig4 =px.box(temp_df[temp_df['LOCALITY_WO_CITY']== selected_sector1], x='BEDROOM_NUM',y='PRICE')
else:
    fig4 = px.box(temp_df, x='BEDROOM_NUM',y='PRICE')
st.plotly_chart(fig4,use_container_width=True)

st.header('PROPERTY_TYPE VS PRICE ANALYSIS')



fig5=plt.figure(figsize=(12, 8))
selected_area = st.selectbox('Select the area:',options=sorted(df['LOCALITY_WO_CITY'].unique().tolist()+['all']))
if selected_area =='all':
    for property in df['PROPERTY_TYPE'].unique():
        prop_df = df[df['PROPERTY_TYPE'] == property]

        sns.kdeplot(prop_df,x='PRICE',label=property, multiple='stack')

else:


    for property in df['PROPERTY_TYPE'].unique():
        prop_df = df[df['PROPERTY_TYPE'] == property]

        sns.kdeplot(prop_df[prop_df['LOCALITY_WO_CITY'] == selected_area],x='PRICE',label=property, multiple='stack')
plt.legend()
st.pyplot(fig5)