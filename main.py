import requests
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("PROJECT_API_KEY")

st.set_page_config(page_title="Movie Details",page_icon="🎬")
st.title("Movie Details  🎬")

st.write("Enter the Movie name and click on the buttom to get the Movie Details")
movie = st.text_input("Enter movie name")

API_URL = f"https://www.omdbapi.com/?t={movie}&apikey={API_KEY}"

if st.button("Fetch Movie Data"):
    response = requests.get(API_URL)
    data=response.json()
    if(data["Response"] == "True"):
        
        Title = data["Title"]
        Released = data["Released"]
        Time = data["Runtime"]
        Director = data["Director"]
        Actors = data["Actors"]
        Rating = data["imdbRating"]
        Language = data["Language"]
        Country = data["Country"]
        Poster = data["Poster"]
        if(Poster != "N/A"):
            st.image(Poster)
        else:
            st.error("Poster Not Available")

        col1,col2 = st.columns(2)
        col3,col4 = st.columns(2)
        col5,col6 = st.columns(2)
        col1.metric("Movie Name",f"{Title}")
        col2.metric("Released",f"{Released}")
        col3.metric("Time",f"{Time}")
        col4.metric("Rating",f"{Rating}")
        col5.metric("Language",f"{Language}")
        col6.metric("Country",f"{Country}")
        st.metric("Director",f"{Director}")
        st.write("Actors")
        st.write(f"<p style='font-size:34px;'>{Actors}</p>", unsafe_allow_html=True)
        
    else:
        st.error("Invalid Movie Name")    
            

