
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.utils import get_color_from_hex

class AuraAI(App):

    def build(self):
        Window.clearcolor = get_color_from_hex("#080D1B")

        layout = BoxLayout(
            orientation="vertical",
            padding=30,
            spacing=25
        )

        title = Label(
            text="[b]AURA AI[/b]",
            markup=True,
            font_size=36,
            color=(0.1, 0.8, 1, 1)
        )

        self.status = Label(
            text="Я готова тебя слушать",
            font_size=20
        )

        self.mic_button = Button(
            text="🎤\nНАЧАТЬ ОБЩЕНИЕ",
            font_size=24,
            background_color=(0.0, 0.55, 0.9, 1)
        )

        self.mic_button.bind(on_press=self.listen)

        layout.add_widget(title)
        layout.add_widget(self.status)
        layout.add_widget(self.mic_button)

        return layout

    def listen(self, instance):
        self.status.text = "Скоро я услышу тебя!"

AuraAI().run()
