import streamlit as st
import pickle
import pandas as pd
import numpy as np
import base64
from streamlit_option_menu import option_menu

# ---------------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------------

st.set_page_config(
    page_title="Used Car Price Prediction",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# BACKGROUND IMAGE (FIXED)
# ---------------------------------------------------------

def add_bg_from_local(image_file):
    with open(image_file, "rb") as image:
        encoded = base64.b64encode(image.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background:
                linear-gradient(
                    rgba(0,0,0,0.75),
                    rgba(0,0,0,0.75)
                ),
                url("data:image/jpg;base64,{encoded}");

            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

add_bg_from_local(r"C:\Users\mvard\Downloads\bg_img.jpg")

# ---------------------------------------------------------
# LOAD MODEL
# ---------------------------------------------------------

model = pickle.load(open("used_car_model.save", "rb"))
scaler = pickle.load(open("used_car_scaler.save", "rb"))
model_columns = pickle.load(open("model_columns.save", "rb"))

# ---------------------------------------------------------
# CUSTOM CSS (FIXED - REMOVED BACKGROUND PART)
# ---------------------------------------------------------

st.markdown("""
<style>

/* TEXT */
html, body, [class*="css"]{
    color:white;
}

label{
    color:white !important;
}

/* SIDEBAR */
[data-testid="stSidebar"]{
    background: rgba(10,15,30,0.95);
    border-right:1px solid rgba(255,255,255,0.08);
}

/* HERO */
.hero{
    padding:35px 30px;
    border-radius:30px;
    text-align:center;
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(18px);
    border:1px solid rgba(255,255,255,0.10);
    box-shadow:0 10px 40px rgba(0,0,0,0.25);
    animation: fadeIn 1s ease;
}

.hero h1{
    font-size:52px;
    font-weight:800;
}

.hero p{
    font-size:20px;
    color:#d1d5db !important;
    margin-top:15px;
}

/* CARD */
.card{
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(18px);
    border:1px solid rgba(255,255,255,0.10);
    padding:30px;
    border-radius:28px;
    box-shadow:0 10px 40px rgba(0,0,0,0.25);
    transition:0.4s ease;
}

.card:hover{
    transform: translateY(-8px);
    box-shadow:0 15px 50px rgba(6,182,212,0.35);
}

/* BUTTON */
.stButton > button{
    width:100%;
    height:3.5em;
    border:none;
    border-radius:18px;
    font-size:20px;
    font-weight:700;
    color:white;
    background: linear-gradient(90deg,#2563eb,#06b6d4);
}

.stButton > button:hover{
    transform:scale(1.03);
}

/* RESULT */
.result-card{
    text-align:center;
    padding:45px;
    margin-top:30px;
    border-radius:30px;
    background: linear-gradient(135deg,#2563eb,#06b6d4);
}

.result-card *{
    color:white !important;
}

/* IMAGE */
img{
    border-radius:22px;
}

/* ANIMATION */
@keyframes fadeIn{
    from{opacity:0; transform:translateY(20px);}
    to{opacity:1; transform:translateY(0px);}
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------

with st.sidebar:

    st.image(r"C:\Users\mvard\Downloads\car_nav.jpg", width=170)

    selected = option_menu(
        menu_title="Navigation",
        options=["Home", "Prediction", "About"],
        icons=["house-fill", "currency-rupee", "info-circle-fill"],
        menu_icon="car-front-fill",
        default_index=0,
    )

# ---------------------------------------------------------
# HOME
# ---------------------------------------------------------

if selected == "Home":

    # HERO SECTION
    st.markdown("""
    <div class="hero">
        <h1>🚘 AI Powered Used Car Price Prediction</h1>
        <p>Predict resale value instantly using Machine Learning</p>
    </div>
    """, unsafe_allow_html=True)

    # IMAGE SECTION (CENTERED + CONTROLLED SIZE)
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.image(
            r"C:\Users\mvard\Downloads\car_home.jpg",
            width=900
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # FEATURE CARDS SECTION
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
            <h2>⚡ Instant Prediction</h2>
            <p>Get accurate used car valuation instantly using AI-powered models.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <h2>🤖 Smart AI System</h2>
            <p>Advanced Machine Learning algorithms trained on real market data.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            <h2>📊 Premium Dashboard</h2>
            <p>Modern analytics dashboard with interactive futuristic UI.</p>
        </div>
        """, unsafe_allow_html=True)

# ---------------------------------------------------------
# PREDICTION PAGE
# ---------------------------------------------------------

elif selected == "Prediction":

    st.title("💰 Predict Used Car Price")

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("📋 Enter Car Details")

    st.markdown("<br>", unsafe_allow_html=True)

    km_driven = st.number_input(
        "Kilometers Driven",
        min_value=0,
        step=1000
    )

    car_age = st.number_input(
        "Car Age (Years)",
        min_value=0,
        step=1
    )

    fuel = st.selectbox(
        "Fuel Type",
        ["Diesel", "Petrol", "CNG", "LPG"]
    )

    seller_type = st.selectbox(
        "Seller Type",
        ["Dealer", "Individual", "Trustmark Dealer"]
    )

    transmission = st.selectbox(
        "Transmission",
        ["Manual", "Automatic"]
    )

    owner = st.selectbox(
        "Owner Type",
        [
            "First Owner",
            "Second Owner",
            "Third Owner",
            "Fourth & Above Owner"
        ]
    )

    brand = st.selectbox(
        "Brand",
        [
            "Maruti",
            "Hyundai",
            "Honda",
            "Toyota",
            "Ford",
            "BMW",
            "Audi",
            "Chevrolet",
            "Tata",
            "Mahindra"
        ]
    )

    car_model = st.selectbox(
        "Car Model",
        [
            "Swift Dzire",
            "i20 Sportz",
            "City VX",
            "Creta SX",
            "Baleno Delta",
            "Fortuner",
            "Innova",
            "X5",
            "A4"
        ]
    )

    st.markdown("</div>", unsafe_allow_html=True)

    # ---------------------------------------------------------
    # CREATE INPUT DATAFRAME
    # ---------------------------------------------------------

    input_df = pd.DataFrame(columns=model_columns)

    input_df.loc[0] = 0

    input_df["km_driven"] = km_driven
    input_df["car_age"] = car_age

    fuel_column = "fuel_" + fuel
    if fuel_column in input_df.columns:
        input_df[fuel_column] = 1

    seller_column = "seller_type_" + seller_type
    if seller_column in input_df.columns:
        input_df[seller_column] = 1

    transmission_column = "transmission_" + transmission
    if transmission_column in input_df.columns:
        input_df[transmission_column] = 1

    owner_column = "owner_" + owner
    if owner_column in input_df.columns:
        input_df[owner_column] = 1

    brand_column = "brand_" + brand
    if brand_column in input_df.columns:
        input_df[brand_column] = 1

    model_column = "car_model_" + car_model
    if model_column in input_df.columns:
        input_df[model_column] = 1

    # ---------------------------------------------------------
    # SCALE INPUT
    # ---------------------------------------------------------

    input_scaled = scaler.transform(input_df)

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------------------------------------------------------
    # PREDICTION BUTTON
    # ---------------------------------------------------------

    if st.button("🔮 Predict Car Price"):

        prediction = model.predict(input_scaled)

        prediction = np.expm1(prediction)

        predicted_price = prediction[0]

        result_html = f"""
<div class="result-card">

<h3>🚘 Estimated Car Value</h3>

<h1>₹ {predicted_price:,.0f}</h1>

<p>
AI-powered resale price prediction
based on current market trends
</p>

</div>
"""

        st.markdown(result_html, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.info("📈 Market Demand: High")

        with col2:
            st.success("🔥 Good Resale Value")

        with col3:
            st.warning("💡 Best Time To Sell: Within 1 Year")

# ---------------------------------------------------------
# ABOUT PAGE
# ---------------------------------------------------------

elif selected == "About":

    st.title("ℹ️ About Project")

    st.markdown("""
<div class="card">

<h2>🚘 Used Car Price Prediction System</h2>

<p>
This project predicts used car resale value
using Machine Learning algorithms.
</p>

<h3>📌 Features Used</h3>

<p>
✔️ Kilometers Driven <br>
✔️ Car Age <br>
✔️ Fuel Type <br>
✔️ Seller Type <br>
✔️ Transmission <br>
✔️ Owner History <br>
✔️ Brand & Model
</p>

<h3>🛠️ Technologies</h3>

<p>
✔️ Python <br>
✔️ Streamlit <br>
✔️ Scikit-Learn <br>
✔️ Machine Learning <br>
✔️ Pickle
</p>

<h3>🎯 Objective</h3>

<p>
To provide a smart, modern, and AI-powered platform
for predicting used car resale prices accurately
and instantly using Machine Learning techniques.

The application helps users make better buying
and selling decisions through fast predictions,
interactive analytics, and a premium user experience.
</p>

</div>
""", unsafe_allow_html=True)