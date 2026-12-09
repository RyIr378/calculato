import math
import random
from dataclasses import field

import flet as ft


@ft.control
class CalcButton(ft.Button):
    expand: int = field(default_factory=lambda: 1)


@ft.control
class DigitButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_24
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.ORANGE
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ExtraActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.BLUE_GREY_100
    color: ft.Colors = ft.Colors.BLACK


@ft.control
class ScientificButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_10
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class CalculatorApp(ft.Container):
    def init(self):
        self.reset()
        self.memory = 0
        self.radian = True
        self.scientific = True
        self.width = 1050
        self.bgcolor = ft.Colors.BLACK
        self.border_radius = ft.BorderRadius.all(20)
        self.padding = 20
        self.result = ft.Text(value="0", color=ft.Colors.WHITE, size=20)
        self.angle = ft.Text(value="Rad", color=ft.Colors.WHITE, size=12, expand=True)
        self.mode_button = ScientificButton(
            icon=ft.Icons.CALCULATE, on_click=self.mode_clicked
        )
        self.second_labels = {
            "eˣ": "yˣ",
            "yˣ": "eˣ",
            "10ˣ": "2ˣ",
            "2ˣ": "10ˣ",
            "ln": "logᵧ",
            "logᵧ": "ln",
            "log₁₀": "log₂",
            "log₂": "log₁₀",
            "sin": "sin⁻¹",
            "sin⁻¹": "sin",
            "cos": "cos⁻¹",
            "cos⁻¹": "cos",
            "tan": "tan⁻¹",
            "tan⁻¹": "tan",
            "sinh": "sinh⁻¹",
            "sinh⁻¹": "sinh",
            "cosh": "cosh⁻¹",
            "cosh⁻¹": "cosh",
            "tanh": "tanh⁻¹",
            "tanh⁻¹": "tanh",
        }

        self.content = ft.Column(
            controls=[
                ft.Row(
                    controls=[self.angle, self.result],
                    alignment=ft.MainAxisAlignment.END,
                    vertical_alignment=ft.CrossAxisAlignment.END,
                ),
                ft.Row(
                    controls=[
                        ScientificButton(content="(", on_click=self.button_clicked),
                        ScientificButton(content=")", on_click=self.button_clicked),
                        ScientificButton(content="mc", on_click=self.button_clicked),
                        ScientificButton(content="m+", on_click=self.button_clicked),
                        ScientificButton(content="m-", on_click=self.button_clicked),
                        ScientificButton(content="mr", on_click=self.button_clicked),
                        ExtraActionButton(content="AC", on_click=self.button_clicked),
                        ExtraActionButton(content="+/-", on_click=self.button_clicked),
                        ExtraActionButton(content="%", on_click=self.button_clicked),
                        ActionButton(content="/", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        ScientificButton(content="2nd", on_click=self.button_clicked),
                        ScientificButton(content="x²", on_click=self.button_clicked),
                        ScientificButton(content="x³", on_click=self.button_clicked),
                        ScientificButton(content="xʸ", on_click=self.button_clicked),
                        ScientificButton(content="eˣ", on_click=self.button_clicked),
                        ScientificButton(content="10ˣ", on_click=self.button_clicked),
                        DigitButton(content="7", on_click=self.button_clicked),
                        DigitButton(content="8", on_click=self.button_clicked),
                        DigitButton(content="9", on_click=self.button_clicked),
                        ActionButton(content="*", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        ScientificButton(content="1/x", on_click=self.button_clicked),
                        ScientificButton(content="²√x", on_click=self.button_clicked),
                        ScientificButton(content="³√x", on_click=self.button_clicked),
                        ScientificButton(content="ʸ√x", on_click=self.button_clicked),
                        ScientificButton(content="ln", on_click=self.button_clicked),
                        ScientificButton(content="log₁₀", on_click=self.button_clicked),
                        DigitButton(content="4", on_click=self.button_clicked),
                        DigitButton(content="5", on_click=self.button_clicked),
                        DigitButton(content="6", on_click=self.button_clicked),
                        ActionButton(content="-", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        ScientificButton(content="x!", on_click=self.button_clicked),
                        ScientificButton(content="sin", on_click=self.button_clicked),
                        ScientificButton(content="cos", on_click=self.button_clicked),
                        ScientificButton(content="tan", on_click=self.button_clicked),
                        ScientificButton(content="e", on_click=self.button_clicked),
                        ScientificButton(content="EE", on_click=self.button_clicked),
                        DigitButton(content="1", on_click=self.button_clicked),
                        DigitButton(content="2", on_click=self.button_clicked),
                        DigitButton(content="3", on_click=self.button_clicked),
                        ActionButton(content="+", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        self.mode_button,
                        ScientificButton(content="sinh", on_click=self.button_clicked),
                        ScientificButton(content="cosh", on_click=self.button_clicked),
                        ScientificButton(content="tanh", on_click=self.button_clicked),
                        ScientificButton(content="π", on_click=self.button_clicked),
                        ScientificButton(content="Deg", on_click=self.button_clicked),
                        ScientificButton(content="Rand", on_click=self.button_clicked),
                        DigitButton(content="0", on_click=self.button_clicked),
                        DigitButton(content=".", on_click=self.button_clicked),
                        ActionButton(content="=", on_click=self.button_clicked),
                    ]
                ),
            ]
        )

        self.scientific_buttons = []
        for row in self.content.controls:
            for control in row.controls:
                if isinstance(control, ScientificButton) and control is not self.mode_button:
                    self.scientific_buttons.append(control)

    def button_clicked(self, e):
        data = e.control.content
        print(f"Button clicked with data = {data}")
        if self.result.value == "Error" or data == "AC":
            self.result.value = "0"
            self.reset()

        elif data in ("1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "."):
            if self.result.value == "0" or self.new_operand:
                self.result.value = data
                self.new_operand = False
            else:
                self.result.value = self.result.value + data

        elif data in ("+", "-", "*", "/", "xʸ", "yˣ", "ʸ√x", "logᵧ", "EE"):
            self.result.value = self.calculate(
                self.operand1, float(self.result.value), self.operator
            )
            self.operator = data
            if self.result.value == "Error":
                self.operand1 = "0"
            else:
                self.operand1 = float(self.result.value)
            self.new_operand = True

        elif data in ("="):
            self.result.value = self.calculate(
                self.operand1, float(self.result.value), self.operator
            )
            self.reset()

        elif data in ("%"):
            self.result.value = float(self.result.value) / 100
            self.reset()

        elif data in ("+/-"):
            if float(self.result.value) > 0:
                self.result.value = "-" + str(self.result.value)

            elif float(self.result.value) < 0:
                self.result.value = str(
                    self.format_number(abs(float(self.result.value)))
                )

        elif data in (
            "x²",
            "x³",
            "eˣ",
            "10ˣ",
            "2ˣ",
            "1/x",
            "²√x",
            "³√x",
            "ln",
            "log₁₀",
            "log₂",
            "x!",
            "sin",
            "cos",
            "tan",
            "sin⁻¹",
            "cos⁻¹",
            "tan⁻¹",
            "sinh",
            "cosh",
            "tanh",
            "sinh⁻¹",
            "cosh⁻¹",
            "tanh⁻¹",
        ):
            self.result.value = self.scientific_calculate(
                float(self.result.value), 0, data
            )
            self.new_operand = True

        elif data == "π":
            self.result.value = math.pi
            self.new_operand = True

        elif data == "e":
            self.result.value = math.e
            self.new_operand = True

        elif data == "Rand":
            self.result.value = random.random()
            self.new_operand = True

        elif data == "Deg":
            self.radian = False
            e.control.content = "Rad"
            self.angle.value = ""

        elif data == "Rad":
            self.radian = True
            e.control.content = "Deg"
            self.angle.value = "Rad"

        elif data == "2nd":
            for button in self.scientific_buttons:
                if button.content in self.second_labels:
                    button.content = self.second_labels[button.content]

        elif data == "mc":
            self.memory = 0

        elif data == "m+":
            self.memory = self.memory + float(self.result.value)
            self.new_operand = True

        elif data == "m-":
            self.memory = self.memory - float(self.result.value)
            self.new_operand = True

        elif data == "mr":
            self.result.value = self.format_number(self.memory)
            self.new_operand = True

        elif data == "(":
            self.stack.append([self.operand1, self.operator])
            self.operand1 = 0
            self.operator = "+"
            self.new_operand = True

        elif data == ")":
            if len(self.stack) > 0:
                self.result.value = self.calculate(
                    self.operand1, float(self.result.value), self.operator
                )
                self.operand1, self.operator = self.stack.pop()
                self.new_operand = True

        self.update()

    def mode_clicked(self, e):
        self.scientific = not self.scientific
        for button in self.scientific_buttons:
            button.visible = self.scientific
        self.angle.visible = self.scientific
        if self.scientific:
            self.width = 1050
        else:
            self.width = 350
        self.update()

    def format_number(self, num):
        if num % 1 == 0:
            return int(num)
        else:
            return num

    def calculate(self, operand1, operand2, operator):
        if operator == "+":
            return self.format_number(operand1 + operand2)

        elif operator == "-":
            return self.format_number(operand1 - operand2)

        elif operator == "*":
            return self.format_number(operand1 * operand2)

        elif operator == "/":
            if operand2 == 0:
                return "Error"
            else:
                return self.format_number(operand1 / operand2)

        elif operator in ("xʸ", "yˣ", "ʸ√x", "logᵧ", "EE"):
            return self.scientific_calculate(operand1, operand2, operator)

    def scientific_calculate(self, x, y, operator):
        try:
            if operator == "x²":
                value = math.pow(x, 2)
            elif operator == "x³":
                value = math.pow(x, 3)
            elif operator == "eˣ":
                value = math.exp(x)
            elif operator == "10ˣ":
                value = math.pow(10, x)
            elif operator == "2ˣ":
                value = math.pow(2, x)
            elif operator == "1/x":
                value = 1 / x
            elif operator == "²√x":
                value = math.sqrt(x)
            elif operator == "³√x":
                value = math.cbrt(x)
            elif operator == "ln":
                value = math.log(x)
            elif operator == "log₁₀":
                value = math.log10(x)
            elif operator == "log₂":
                value = math.log2(x)
            elif operator == "x!":
                value = math.gamma(x + 1)
            elif operator == "sin":
                value = math.sin(self.to_radian(x))
            elif operator == "cos":
                value = math.cos(self.to_radian(x))
            elif operator == "tan":
                value = math.tan(self.to_radian(x))
            elif operator == "sin⁻¹":
                value = self.from_radian(math.asin(x))
            elif operator == "cos⁻¹":
                value = self.from_radian(math.acos(x))
            elif operator == "tan⁻¹":
                value = self.from_radian(math.atan(x))
            elif operator == "sinh":
                value = math.sinh(x)
            elif operator == "cosh":
                value = math.cosh(x)
            elif operator == "tanh":
                value = math.tanh(x)
            elif operator == "sinh⁻¹":
                value = math.asinh(x)
            elif operator == "cosh⁻¹":
                value = math.acosh(x)
            elif operator == "tanh⁻¹":
                value = math.atanh(x)
            elif operator == "xʸ":
                value = math.pow(x, y)
            elif operator == "yˣ":
                value = math.pow(y, x)
            elif operator == "ʸ√x":
                value = math.pow(x, 1 / y)
            elif operator == "logᵧ":
                value = math.log(x, y)
            elif operator == "EE":
                value = x * math.pow(10, y)
            return self.format_number(value)
        except (ValueError, ZeroDivisionError, OverflowError):
            return "Error"

    def to_radian(self, x):
        if self.radian:
            return x
        else:
            return math.radians(x)

    def from_radian(self, x):
        if self.radian:
            return x
        else:
            return math.degrees(x)

    def reset(self):
        self.operator = "+"
        self.operand1 = 0
        self.new_operand = True
        self.stack = []


def main(page: ft.Page):
    page.title = "Appleの電卓のパクリ"
    calc = CalculatorApp()

    page.add(calc)


if __name__ == "__main__":
    ft.run(main)
