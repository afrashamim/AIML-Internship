import streamlit as st
import pandas as pd
import numpy as np
df = pd.DataFrame(
    np.random.randn(10, 3),
    columns=["A", "B", "C"]
)
st.write("Random DataFrame:", df)
st.line_chart(df)
st.bar_chart(df)