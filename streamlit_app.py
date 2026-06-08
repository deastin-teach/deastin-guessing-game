import streamlit as st
import random

st.title("Number Guessing Game")
st.subheader(
    "Guess a number from 1 to 100"
)

if 'secret' not in st.session_state:
    st.session_state.secret = random.randint(1,100)

if 'attempts' not in st.session_state:
    st.session_state.attempts = 0

guess = st.number_input('Input Guess', min_value=1, max_value=100, step=1)

if st.button('Submit Guess'):
    st.session_state.attempts += 1
    st.write('You guessed ', str(guess))
    if guess < st.session_state.secret:
        st.warning('Sorry, too low')
    elif guess > st.session_state.secret:
        st.warning('Sorry, too high')
    else:
        st.success('Correct!')

    if guess != st.session_state.secret:
        diff = abs(guess - st.session_state.secret)
        if diff <= 5:
            st.info('Hot')
        elif diff <= 10:
            st.info('Warm')
        else:
            st.info('Cold')

    if guess != st.session_state.secret and st.session_state.attempts >= 5:
        st.error('You lose')
        st.session_state.secret = random.randint(1,100)
        st.session_state.attempts = 0
        st.info('A new number has been generated. Try again!')

if guess==st.session_state.secret:
    if st.button('Play again'):
        st.session_state.secret = random.randint(1,100)
        st.session_state.attempts = 0
        st.rerun()