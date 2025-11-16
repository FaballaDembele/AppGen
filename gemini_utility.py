import os 
import json
import google.generativeai as genai
from PIL import Image

#get the working dirctory
working_directory=os.path.dirname(os.path.abspath(__file__))    

config_file_path=f"{working_directory}/config.json"

config_data=json.load(open(config_file_path))
GOOGLE_API_KEY=config_data["GOOGLE_API_KEY"]


#configguring google.generativeai with api key
genai.configure(api_key=GOOGLE_API_KEY)

#function for chatbot model
def load_gemini_pro_model():
    gemini_pro_model=genai.GenerativeModel(model_name="gemini-2.5-pro")
    return gemini_pro_model

#function for image captioning model
def gemini_pro_vision(prompt,image):
    gemini_pro_vision_model=genai.GenerativeModel(model_name="gemini-2.5-flash-image")
    response=gemini_pro_vision_model.generate_content([prompt,image])
    result=response.text
    return result

# image=Image.open("test.png")
# prompt="Describe the image in a single sentence."
# result=gemini_pro_vision(prompt,image)
# print("Image Caption:",result)