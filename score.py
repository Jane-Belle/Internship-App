import streamlit as st
import time 

st.title("Maths Core Prediction")

st.header('Data Collection Section')


with st.form("data_form"):
    name = st.text_input('👤Enter your name:')
    age = st.slider('Select your age:', 15, 30)
    area = st.selectbox('🏠Where do you stay?', ['Ayeduase', 'New Site', 'Boadi', 'Appiadu', 'On-Campus'])
    submit = st.form_submit_button('Submit Data')

    if submit:
        progress_text = st.info("Submitting your data...")
        time.sleep(1)
        progress_text.empty()
        st.success(f'Thank you {name}, your data has been submitted 🎉!') 
        st.balloons() 
        
st.title('Image Upload Section')
uploaded_file = st.file_uploader("Upload your image here...", type=["jpg", "png", "jpeg"])


if uploaded_file is not None:
    st.image(uploaded_file, caption="Uploaded image")
    st.header("Prediction Section")
    gender = st.radio("Enter your gender:", ['Male', 'Female'])
    parent_education = st.selectbox("Select your Parent Education Level", [
        'some high school',
        'high school',
        'some college',
        "associate's degree",
        "bachelor's degree",
        "master's degree"
    ])
    test_prep = st.selectbox("Did student complete a test prep course?", ['Completed', 'None'])
    if st.button("Make Prediction"):
        st.success("Prediction Submitted!")
        st.write(f"Gender: {gender}")
        st.write(f"Parent Education Level: {parent_education}")
        st.write(f"Test Prep Course: {test_prep}")
else:
    st.info("Please upload an image before the prediction form will appear.")