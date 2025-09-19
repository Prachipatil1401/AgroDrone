import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import matplotlib.pyplot as plt

# Load trained model
model = load_model("models/cabbage_disease_model.h5")

# Define labels (same as train_generator.class_indices)
labels = {0: "Alternaria_spot", 1: "Black_rot", 2: "Downy_mildew", 3: "Healthy"}

# Path to test image (replace with your photo)
img_path = r"C:/Users/pp187/APP1/test_image.jpeg"




# Preprocess image
img = image.load_img(img_path, target_size=(224, 224))
img_array = image.img_to_array(img) / 255.0
img_array = np.expand_dims(img_array, axis=0)

# Prediction
pred = model.predict(img_array)
class_id = np.argmax(pred)
confidence = np.max(pred)

# Show results
print(f"Prediction: {labels[class_id]} ✅ with {confidence*100:.2f}% confidence")

plt.imshow(img)
plt.title(f"{labels[class_id]} ({confidence*100:.2f}%)")
plt.axis("off")
plt.show()
