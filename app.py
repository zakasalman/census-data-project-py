
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

df = pd.read_csv('example.csv')

st.set_page_config(layout='wide')

list_of_states = list(df['State'].unique())
list_of_states.insert(0, 'Overall India')

st.sidebar.title('India ka Census')

state_select = st.sidebar.selectbox(
    'Select State',
    list_of_states
)

primary = st.sidebar.selectbox(
    'Select Primary Parameter',
    sorted(df.columns[5:])
)

secondry = st.sidebar.selectbox(
    'Select Secondry Parameter',
    sorted(df.columns)
)

plot = st.sidebar.button('Plot Graph')

if plot:

    st.text('Size Represents Primary Parameter')
    st.text('Colour represents Secondry Parameter')

    if state_select == 'Overall India':
        plot_df = df.copy()
    else:
        plot_df = df[df['State'] == state_select].copy()

    # Ensure selected parameters are numeric
    plot_df[primary] = pd.to_numeric(
        plot_df[primary], errors='coerce'
    )

    plot_df[secondry] = pd.to_numeric(
        plot_df[secondry], errors='coerce'
    )

    # Remove rows with missing map coordinates or selected values
    plot_df = plot_df.dropna(
        subset=['Latitude', 'Longitude', primary, secondry]
    )

    # Plot the map
    fig = px.scatter_map(
        plot_df,
        lat='Latitude',
        lon='Longitude',
        size=primary,
        color=secondry,
        size_max=35,
        width=1200,
        height=700,
        zoom=3,
        map_style='carto-positron',
        hover_name='District'
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
