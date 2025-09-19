from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class LoginScreen(BoxLayout):
    def __init__(self, **kwargs):
        super(LoginScreen, self).__init__(**kwargs)
        self.orientation = "vertical"
        self.padding = 20
        self.spacing = 10

        # Title
        self.add_widget(Label(text="Plant Leaf Disease",
                              font_size=24,
                              bold=True,
                              size_hint=(1, 0.2),
                              halign="center"))

        # Email input
        self.email = TextInput(hint_text="Email",
                               multiline=False,
                               size_hint=(1, 0.2))
        self.add_widget(self.email)

        # Password input
        self.password = TextInput(hint_text="Password",
                                  multiline=False,
                                  password=True,
                                  size_hint=(1, 0.2))
        self.add_widget(self.password)

        # Login button
        self.login_btn = Button(text="LOGIN",
                                size_hint=(1, 0.2),
                                background_color=(0.3, 0.3, 0.3, 1))
        self.login_btn.bind(on_press=self.login)
        self.add_widget(self.login_btn)

        # Signup button
        self.signup_btn = Button(text="Sign Up",
                                 size_hint=(1, 0.2),
                                 background_color=(0.3, 0.3, 0.3, 1))
        self.signup_btn.bind(on_press=self.signup)
        self.add_widget(self.signup_btn)

    def login(self, instance):
        print("Login pressed → Email:", self.email.text,
              "Password:", self.password.text)

    def signup(self, instance):
        print("Sign Up pressed → redirecting to signup page...")


class PlantApp(App):
    def build(self):
        return LoginScreen()


if __name__ == "__main__":
    PlantApp().run()
