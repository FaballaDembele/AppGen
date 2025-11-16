import os
import streamlit as st
from streamlit_option_menu import option_menu
from gemini_utility import (load_gemini_pro_model, gemini_pro_vision)
from PIL import Image


working_directory=os.path.dirname(os.path.abspath(__file__))

print(working_directory)

#setting up the page configuratuon

st.set_page_config(
    page_title="AppGen",
    page_icon=":robot_face:",
    layout="centered"
)

with st.sidebar:
    selected= option_menu(menu_title="Gemini AI",
                          options=["ChatBot","Image Captioning","Embed Text","Ask anything"],
                          menu_icon="robot",
                          icons=["chat-dots-fill","image-fill","file-earmark-text","question-circle"],default_index=0)

def translate_role_for_streamlit(user_role):
    if user_role=='model':
        return "assistant"
    else:
        return user_role

if selected == "ChatBot":
    model=load_gemini_pro_model()

    #initialize chat session in streamlit if not already present
    if 'chat_session' not in st.session_state:
        st.session_state.chat_session=model.start_chat(history=[])

    #streamlit page title
    st.title("ChatBot 🤖")

    #display the chat history
    for message in st.session_state.chat_session.history:
        with st.chat_message(translate_role_for_streamlit(message.role)):
            st.markdown(message.content)
    
    #input field for user message
    user_prompt= st.chat_input("Type your message here...")
    if user_prompt:
        st.chat_message("user").markdown(user_prompt)

        #get the response from gemini pro model
        response=st.session_state.chat_session.send_message(user_prompt)
        #st.chat_message("assistant").markdown(response.text)
        with st.chat_message("assistant"):
            st.markdown(response.text)

if selected == "Image Captioning":
    st.title("Image Captioning 🖼️")

    uploaded_image= st.file_uploader("Upload an image", type=["png","jpg","jpeg"])
    if st.button("Generate Caption"):
        image=Image.open(uploaded_image)

        col1,col2=st.columns(2)

        with col1:
            resized_image=image.resize((800,500))
            st.image(resized_image)

        
        default_prompt="write a short caption for this image"

        #getting the response from gemini-pro-vision
        caption=gemini_pro_vision(default_prompt,image)

        with col2:
            st.info(caption)

    # prompt= st.text_input("Enter a prompt for image captioning",value="Describe the image in a single sentence.")

    # if uploaded_image and prompt:
    #     image= uploaded_image.read()
    #     caption= gemini_pro_vision(prompt,image)

    #     st.subheader("Generated Caption:")
    #     st.write(caption)