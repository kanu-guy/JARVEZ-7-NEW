from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class JARVEZ(App):

    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=30,
            spacing=20
        )

        layout.add_widget(Label(
            text="JARVEZ 7.0",
            font_size=35
        ))

        layout.add_widget(Label(
            text="Hello Boss! Main taiyar hoon.",
            font_size=20
        ))

        button = Button(
            text="START JARVEZ",
            font_size=22
        )

        layout.add_widget(button)

        return layout

JARVEZ().run()
