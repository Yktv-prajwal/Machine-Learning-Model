
import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image, ImageOps

# Load trained model
model = tf.keras.models.load_model(
    "models/digit_model.keras"
)

st.set_page_config(page_title="Digit Recognition AI")

st.title("Handwritten Digit Recognition")
st.write("Upload an image of a handwritten digit (0-9).")

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("L")

    st.image(image, caption="Uploaded Image")

    # Resize image
    image = ImageOps.fit(image, (28, 28))

    # Convert to array
    image_array = np.array(image)

    # Invert if background is mostly white
    if image_array.mean() > 127:
        image_array = 255 - image_array

    # Normalize
    image_array = image_array.astype("float32") / 255.0

    # Reshape
    image_array = image_array.reshape(1, 28, 28, 1)

    # Prediction
    predictions = model.predict(image_array, verbose=0)

    digit = np.argmax(predictions)
    confidence = np.max(predictions) * 100

    st.success(f"Predicted Digit: {digit}")

    st.metric(
        "Prediction Confidence",
        f"{confidence:.2f}%"
    )

    st.write("Prediction probabilities")

    st.bar_chart(predictions[0])
