from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window

class CalculatorApp(App):
    def build(self):
        Window.clearcolor = (0.05, 0.05, 0.05, 1)

        root = BoxLayout(orientation="vertical", padding=10, spacing=10)

        self.display = Label(
            text="0",
            font_size=55,
            halign="right",
            valign="middle",
            size_hint=(1, 0.35)
        )
        root.add_widget(self.display)

        buttons = [
            ["AC", "DEL", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["00", "0", ".", "="]
        ]

        grid = GridLayout(cols=4, spacing=7)

        for row in buttons:
            for value in row:
                btn = Button(
                    text=value,
                    font_size=25,
                    background_normal="",
                    background_color=(0.2, 0.2, 0.2, 1)
                )
                btn.bind(on_press=self.press)
                grid.add_widget(btn)

        root.add_widget(grid)
        return root

    def press(self, button):
        value = button.text
        current = self.display.text

        if value == "AC":
            self.display.text = "0"
        elif value == "DEL":
            self.display.text = current[:-1] or "0"
        elif value == "=":
            try:
                expression = current.replace("×", "*").replace("÷", "/")
                self.display.text = str(eval(expression))
            except:
                self.display.text = "Error"
        else:
            if current == "0" or current == "Error":
                self.display.text = value
            else:
                self.display.text += value

CalculatorApp().run()
