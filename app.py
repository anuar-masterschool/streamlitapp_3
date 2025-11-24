import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


st.write("# Hello World")

dog_age = st.number_input("Enter your dog's age:", step=10)
human_age = dog_age * 7

st.write(f"Your dog is {human_age} years old in human years.")

values = st.multiselect("Choose your favorite fruits:", ["Apple", "Banana", "Orange", "Grapes", "Mango", "Strawberry"])

for value in values:
    st.write(f"Uuuuuy! {value} is a great choice!")

left_col, right_col = st.columns(2)


with left_col:
    st.write("### Column 1")
    st.write("This is the first column.")
    a = np.array([10, 20, 30, 40, 50])
    st.write(a)
    st.write("Mean of the array:", np.mean(a))

with right_col:
    st.write("### Column 2")
    st.write("This is the second column.")
    # number input with unique key argument
    dog_age_2 = st.number_input("Enter your dog's age again:", step=5, key='dog_age_2')

    df = pd.DataFrame({
        'X': [10, 20, 30, 40, 50], 'Y': [50, 40, 30, 20, 10]})
    st.write(df)
    st.write("Sum of column Y:", df['Y'].sum())

st.write("# Hello and welcome to this tutorial!")

with st.sidebar:
    st.write("## Sidebar")
    st.write("This is the sidebar area.")
    st.write(df)

    st.write("## Sidebar")


    fig, ax = plt.subplots()
    ax.plot(df['X'], df['Y'], "o")

    st.pyplot(fig)

    st.line_chart(df)


df_new = pd.read_csv('data_daily.csv')
st.write(df_new)
