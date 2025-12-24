import streamlit as st
import zipfile

import langchain
from langchain_google_genai import GoogleGenerativeAI, ChatGoogleGenerativeAI

from dotenv import load_dotenv

load_dotenv()

import os

os.environ['GOOGLE_API_KEY'] = os.getenv('gemini')

# End to End Chatbot 11-12-2025
 
st.set_page_config(page_title="AI Chat Application", page_icon="🤖")

st.title("AI  AUTOMATED WEBSITE")
prompt = st.text_area('write about your website')

if st.button('Generate'):
    message = [("system",""" you are a expert in web development mainly on front end.
                so create htl,css,java scripts  code for creating a front end based website
                the output should be in the below format: 
                --html--
                 [HTML code]
                --html--

                --css--
                [CSS code]
                --css--

                --js--
                [JavaScript code]
                --js--
                """)]
    message.append(('user',prompt))
    model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
    response = model.invoke(message)
    with open('index.html','w') as file:
        file.write(response.content.split('--html--')[1])

    with open('style.css','w') as file:
        file.write(response.content.split('--css--')[1])

    with open('script.jss','w') as file:
        file.write(response.content.split('--js--')[1])

    # with zipfile.ZipFile('website.zip','w') as zip:
    #     zip.write('index.html')
    #     zip.write('style.css')
    #     zip.write('script.jss')

    # st.download_button('click here to download',
    #                       data= open('website.zip','rb'),
    #                       file_name='website.zip')

    st.write('success')
    
