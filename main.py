from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.screenmanager import ScreenManager, Screen
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import img_to_array, load_img
import numpy as np
import os

# Load the trained model
model_path = 'models/cabbage_disease_model.h5'
if not os.path.exists(model_path):
    raise FileNotFoundError(f"Model file not found at {model_path}. Please train the model first.")
model = load_model(model_path)

# Class labels
class_labels = ['Black_rot', 'Healthy', 'Altenaria_spot', 'Downy_mildew']


def prepare_image(image_path):
    img = load_img(image_path, target_size=(224, 224))
    img_array = img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array


# ---------------- Screens ----------------
class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super(LoginScreen, self).__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        layout.add_widget(Label(text="Plant Leaf Disease", font_size=24))
        layout.add_widget(TextInput(hint_text="Email"))
        layout.add_widget(TextInput(hint_text="Password", password=True))

        login_btn = Button(text="LOGIN")
        login_btn.bind(on_press=self.go_home)
        layout.add_widget(login_btn)

        signup_btn = Button(text="Sign Up")
        signup_btn.bind(on_press=self.go_register)
        layout.add_widget(signup_btn)

        self.add_widget(layout)

    def go_home(self, instance):
        self.manager.current = "home"

    def go_register(self, instance):
        self.manager.current = "register"


class RegisterScreen(Screen):
    def __init__(self, **kwargs):
        super(RegisterScreen, self).__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        layout.add_widget(Label(text="Plant Leaf Disease", font_size=24))
        layout.add_widget(TextInput(hint_text="Username"))
        layout.add_widget(TextInput(hint_text="Mobile No"))
        layout.add_widget(TextInput(hint_text="Email"))
        layout.add_widget(TextInput(hint_text="Password", password=True))

        reg_btn = Button(text="REGISTER")
        reg_btn.bind(on_press=self.go_home)
        layout.add_widget(reg_btn)

        self.add_widget(layout)

    def go_home(self, instance):
        self.manager.current = "home"


class HomeScreen(Screen):
    def __init__(self, **kwargs):
        super(HomeScreen, self).__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        layout.add_widget(Label(text="Plant Leaf Disease", font_size=24))

        gallery_btn = Button(text="Gallery Photo")
        gallery_btn.bind(on_press=self.predict_dummy)  # later link file chooser
        layout.add_widget(gallery_btn)

        live_btn = Button(text="Live Camera Detection")
        live_btn.bind(on_press=self.predict_dummy)  # later link camera
        layout.add_widget(live_btn)

        self.result_label = Label(text="Result will appear here")
        layout.add_widget(self.result_label)

        self.add_widget(layout)

    def predict_dummy(self, instance):
        # Temporary dummy prediction
        self.result_label.text = "Disease: Bacterial Spot\nTreatment: Use fungicide"


# ---------------- App ----------------
class CabbageApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(LoginScreen(name="login"))
        sm.add_widget(RegisterScreen(name="register"))
        sm.add_widget(HomeScreen(name="home"))
        return sm


if __name__ == "__main__":
    CabbageApp().run()
