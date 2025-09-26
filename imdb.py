import pandas as pd
import numpy as np
import streamlit as st
st.title("🎬 Movie Recommender")

df=pd.read_csv("imdb_top_1000.csv")
df = df.dropna(subset=['Genre', 'IMDB_Rating'])
df['IMDB_Rating'] = pd.to_numeric(df['IMDB_Rating'], errors='coerce')
df = df.dropna(subset=['IMDB_Rating'])
user_genre = st.text_input("Enter a genre (e.g., Action, Drama, Comedy): ").strip()
if st.button("Recommend"):
 matches = df[df['Genre'].str.contains(user_genre, case=False, na=False)]
 top10 = matches.sort_values(by='IMDB_Rating', ascending=False).head(10)
 if top10.empty:
        st.warning(f"No movies found for genre: {user_genre}")
 else:
        st.subheader(f"Top 10 {user_genre.title()} Movies")
        st.table(top10[["Series_Title", "IMDB_Rating.1f"]])