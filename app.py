import streamlit as st
from google import genai
client=genai.Client(api_key=st.secrets['GEMINI_API_KEY'])
st.title('Real AI APP - Day 14')
prompt=st.text_input('Ask me anything:')
if st.button('Ask AI'):
  if prompt=='':
    st.warning('Type a Question First!')
  else:
    with st.spinner('AI is thinking..'):
      response=client.models.generate_content(model='gemini-3.8-flash',contents=prompt)
      st.success(response.text)
