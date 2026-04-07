# chess board color 
import streamlit as st

st.title("Black or White Square")

# columns = list("ABCDEFGH")
r=st.number_input("Enter the row: ",min_value=1, max_value=8, step=1, value=None)
c = st.selectbox("Enter the column:", list("ABCDEFGH")).lower()

c1=['a','c','e','g']
c2=['b','d','f','h']
r1=[1,3,5,7]
r2=[2,4,6,8]

#Result part
if st.button("Check"):
    if r and c:
        if (r in r1 and c in c1) or (r in r2 and c in c2):
           st.write(f"{c.upper()}{r} is Black")
        else:
           st.write(f"{c.upper()}{r} is White")
    else:
        st.write("Please enter values !")
