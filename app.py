import streamlit as st
from ultralytics import YOLO
from PIL import Image
import numpy as np

st.title("📱 Classroom Mobile Phone Detection")

model = YOLO("yolov8n.pt")

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    image = Image.open(uploaded_file)

    results = model(np.array(image))

    annotated = results[0].plot()

    phone_count = 0

    for box in results[0].boxes:
        cls = int(box.cls[0])

        if results[0].names[cls] == "cell phone":
            phone_count += 1

    st.image(
        annotated,
        caption=f"Detected Phones: {phone_count}"
    )