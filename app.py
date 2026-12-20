import streamlit as st
import google.generativeai as genai
genai.configure(api_key=st.secrets['GEMINI_API_KEY'])
model=genai.GenerativeModel('gemini-2.5-flash')
st.title('Real AI APP - Day 14')
prompt=st.text_input('Ask me anything:')
if st.button('Ask AI'):
  if prompt=='':
    st.warning('Type a Question First!')
  else:
    with st.spinner('AI is thinking..'):
      response=model.generate_content(prompt)
      print(response.text)
