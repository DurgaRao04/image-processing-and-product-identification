import streamlit as st
from PIL import Image
import cv2
import requests
import numpy as np

st.title("✅ Library Test: Image Processing & Product Identification")

st.write("All required libraries are installed and working!")

# --- Test 1: Pillow (Image Upload) ---
uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
if uploaded_file:
    # Open image with Pillow
    img = Image.open(uploaded_file)
    st.image(img, caption="Uploaded Image (via Pillow)")

    # --- Test 2: OpenCV (Convert to Grayscale) ---
    img_array = np.array(img)  # Convert Pillow Image -> NumPy array
    gray = cv2.cvtColor(img_array, cv2.COLOR_BGR2GRAY)
    st.image(gray, caption="Grayscale Image (via OpenCV)")

# --- Test 3: Requests (Fetch an image from the internet) ---
url = "https://th.bing.com/th/id/R.8d7969739e05b542de5129e82b3e95ed?rik=MtxbBOkUNFqakg&riu=http%3a%2f%2f2.bp.blogspot.com%2f-vxhfcW9xV4E%2fTVi6C7JYzPI%2fAAAAAAAAADo%2fuQz15oWJzkw%2fs1600%2fLord%2bkrishna%2bHigh%2bDefinition%2bDesktop%2bWallpapers.jpeg&ehk=7P04JRKt3UzD1afFNI1zmdXdfwujOe%2blnLrDw3KRItM%3d&risl=&pid=ImgRaw&r=0"
st.write("Fetching an online image using requests...")
response = requests.get(url, stream=True)
online_img = Image.open(response.raw)
st.image(online_img, caption="Online Image (via requests)") 
