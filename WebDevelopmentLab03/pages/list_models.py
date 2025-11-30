
"""
import google.generativeai as genai

# configure your API key
genai.configure(api_key="AIzaSyAC_iondGZke92Bn_HxWgGte4EqhJ37rHA")

# list all models
models = genai.list_models()

for m in models:
    print(m.name)
    """
import google.generativeai as genai

genai.configure(api_key="AIzaSyD8mO9duOnwItIKpLufYrGuwfkVLwCJEgM")

# try the model
model = genai.GenerativeModel("models/gemini-flash-latest")

try:
    response = model.generate_content("Hello, test if this works.")
    print("Success!")
    print(response.text)
except Exception as e:
    print("Error:", e)
