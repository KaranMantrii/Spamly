import joblib
import streamlit as st
import joblib as jb
from prompt_toolkit import layout

model = joblib.load('spam_detec.pkl')

st.set_page_config(
    page_title='Spamly',
    page_icon=':material/shield:',
    layout='wide'
)
st.markdown("""
<h1 style='text-align:center; color:#00F5FF;'>
🛡️ SPAMLY AI
</h1>
<h4 style='text-align:center; color:#E6F1FF;'>
Detect. Analyze. Eliminate.
</h4>
""", unsafe_allow_html=True)

tab1,tab2 = st.tabs(['Predict','About App'])

with tab1:
    st.subheader("Hello, I am Spamly your Spam Detection Bot")
    option = st.selectbox('Choose a test Email or paste yours in the textbox below:',['You Win a Lottery, Please the click the link below to avail it!','Hello, Mr Wayne I am in need of 1 Billion Dollars please wire them to me asap!', 'Send your Account details i will wire you the money!'])
    email = st.text_area('Enter the email to detect and Terminate Spam:',option)
    predict = st.button('Predict',type='primary',icon=":material/check:",shortcut='Enter')
    if predict:
        if not email.strip():
            st.warning("Enter a Valid Email!",icon=":material/error:")
        else:
            with st.spinner('Checking for the Spammers!!'):
                prediction = model.predict(([email]))[0]
            percent = model.predict_proba([email])
            col1, col2 = st.columns([1,1])

            with col1:
                if prediction == 'spam':
                    st.metric("Prediction",'Spam🚨')
                if prediction == 'ham':
                    st.metric("Prediction",'Safe Email✅')
                    st.balloons()

            with col2:
                if prediction == 'spam':
                    st.metric("Confidence",round(percent[0][1] * 100, 2))
                else:
                    st.metric("Confidence",round(percent[0][0] * 100, 2))

with tab2:
    st.markdown("""
    ## 🛡️ About Spamly AI

    Spamly AI is an intelligent email classification system designed to identify
    and filter unwanted spam messages from legitimate communications.

    Using Machine Learning, Spamly analyzes the content of an email and predicts
    whether it belongs to the **Spam** or **Ham (Safe Email)** category. This helps
    users quickly recognize suspicious messages and reduce the risk of phishing,
    fraud, and other email-based threats.

    ### 🚀 Features
    - Real-time email spam detection
    - Machine Learning powered classification
    - Instant prediction with confidence score
    - User-friendly and responsive interface
    - Built with Python and Streamlit

    ### ⚙️ Technology Stack
    - Python
    - Scikit-learn
    - NumPy
    - Joblib
    - Streamlit

    ### 🎯 Mission
    Spamly aims to provide a simple yet effective solution for identifying
    potentially harmful emails and promoting safer digital communication.

    ---
    © 2026 Spamly AI | Secure • Detect • Protect
    """)

