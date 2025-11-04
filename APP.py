import streamlit as st

#Title
st.title("Welcome Home!")
st.write('Build data apps with just Python!')
st.write('This is the homepage of the app')

st.markdown('**Bold Text** and *italic* text.')
st.header('Headers are easy')
st.subheader('even subheaders!')

name = st.text_input('What\'s your name?')
if name:
    st.write(f'Welcome, {name}!')

if 'count' not in st.session_state:
     st.session_state.counter = 0
if st.button('Add'):
        st.session_state.count += 1
st.write(f'count = {st.session_state.count}')

choice = st.radio('Pick one:', ['Python', 'Java', 'Rust'])
st.write(f'You picked {choice}')                          