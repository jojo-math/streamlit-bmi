import streamlit as st
st.title("Welcome to the BMI Calculator")

weight = st.number_input("Enter your weight in kgs")
status = st.radio('Select your height format: ', ('cms','meters','feet'))

try:
    if status == 'cms':
        height = st.number_input('cms')
        bmi = weight/((height/100)**2)
    elif status == 'meters':
        height = st.number_input('cms')
        bmi = weight/((height)**2)
    else:
        height = st.number_input('cms')
        bmi = weight/((height/3.28)**2)
    st.write("Your BMI is : "+str(bmi))
except:
    print("Zero division Error")

if(st.button('Calculate BMI')):
    st.write('Your BMI index is {}'.format(round(bmi)))

    if bmi<16:
        st.error('You are extremely underweight')
    elif (bmi >= 16 and bmi < 18.5):
        st.warning('You are Underweight')
    elif(bmi >= 18.5 and bmi < 25):
        st.warning("You are healthy")
    elif(bmi >= 25 and bmi < 30):
        st.warning("Overweight")
    elif(bmi >= 3):
        st.error("Extremely overweight")

st.balloons()