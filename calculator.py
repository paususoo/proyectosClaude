#!/usr/bin/env python3
"""
Simple Calculator with GUI
A basic calculator application with a graphical user interface using Tkinter.
"""

import tkinter as tk
from tkinter import font


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora Simple")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#2C3E50")

        # Variables
        self.current_value = ""
        self.operation = ""
        self.first_number = 0
        self.new_number = True

        # Create UI
        self.create_display()
        self.create_buttons()

    def create_display(self):
        """Create the calculator display"""
        display_frame = tk.Frame(self.root, bg="#2C3E50", padx=10, pady=10)
        display_frame.pack(fill="both", expand=True)

        self.display = tk.Entry(
            display_frame,
            font=("Arial", 32, "bold"),
            justify="right",
            bg="#34495E",
            fg="#ECF0F1",
            borderwidth=5,
            relief="flat"
        )
        self.display.pack(fill="both", expand=True, ipady=20)
        self.display.insert(0, "0")

    def create_buttons(self):
        """Create calculator buttons"""
        buttons_frame = tk.Frame(self.root, bg="#2C3E50", padx=10, pady=10)
        buttons_frame.pack(fill="both", expand=True)

        # Button layout
        buttons = [
            ['C', '←', '%', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '=', '=']
        ]

        # Button colors
        number_color = "#3498DB"
        operator_color = "#E67E22"
        special_color = "#E74C3C"
        equals_color = "#27AE60"

        for i, row in enumerate(buttons):
            for j, button_text in enumerate(row):
                # Determine button color
                if button_text in ['C', '←']:
                    bg_color = special_color
                elif button_text in ['/', '*', '-', '+', '%']:
                    bg_color = operator_color
                elif button_text == '=':
                    bg_color = equals_color
                else:
                    bg_color = number_color

                # Create button
                btn = tk.Button(
                    buttons_frame,
                    text=button_text,
                    font=("Arial", 20, "bold"),
                    bg=bg_color,
                    fg="white",
                    activebackground="#95A5A6",
                    activeforeground="white",
                    borderwidth=0,
                    command=lambda x=button_text: self.button_click(x)
                )

                # Special sizing for '0' and '=' buttons
                if button_text == '0':
                    btn.grid(row=i, column=j, columnspan=2, sticky="nsew", padx=2, pady=2)
                elif button_text == '=' and j == 3:
                    continue  # Skip the duplicate '=' position
                else:
                    if button_text == '=':
                        btn.grid(row=i, column=j, columnspan=2, sticky="nsew", padx=2, pady=2)
                    else:
                        btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)

        # Configure grid weights for responsive buttons
        for i in range(5):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            buttons_frame.grid_columnconfigure(j, weight=1)

    def button_click(self, value):
        """Handle button clicks"""
        if value == 'C':
            self.clear()
        elif value == '←':
            self.backspace()
        elif value == '=':
            self.calculate()
        elif value in ['+', '-', '*', '/', '%']:
            self.set_operation(value)
        else:
            self.append_number(value)

    def clear(self):
        """Clear the display and reset calculator"""
        self.current_value = ""
        self.operation = ""
        self.first_number = 0
        self.new_number = True
        self.display.delete(0, tk.END)
        self.display.insert(0, "0")

    def backspace(self):
        """Remove last character from display"""
        current = self.display.get()
        if len(current) > 1:
            self.display.delete(0, tk.END)
            self.display.insert(0, current[:-1])
        else:
            self.display.delete(0, tk.END)
            self.display.insert(0, "0")

    def append_number(self, number):
        """Append number or decimal point to display"""
        current = self.display.get()

        # Handle decimal point
        if number == '.':
            if '.' in current:
                return
            if self.new_number:
                self.display.delete(0, tk.END)
                self.display.insert(0, "0.")
                self.new_number = False
                return

        # Handle new number input
        if self.new_number or current == "0":
            self.display.delete(0, tk.END)
            self.display.insert(0, number)
            self.new_number = False
        else:
            self.display.delete(0, tk.END)
            self.display.insert(0, current + number)

    def set_operation(self, op):
        """Set the operation to perform"""
        try:
            self.first_number = float(self.display.get())
            self.operation = op
            self.new_number = True
        except ValueError:
            self.display.delete(0, tk.END)
            self.display.insert(0, "Error")

    def calculate(self):
        """Perform the calculation"""
        if self.operation == "":
            return

        try:
            second_number = float(self.display.get())
            result = 0

            if self.operation == '+':
                result = self.first_number + second_number
            elif self.operation == '-':
                result = self.first_number - second_number
            elif self.operation == '*':
                result = self.first_number * second_number
            elif self.operation == '/':
                if second_number == 0:
                    self.display.delete(0, tk.END)
                    self.display.insert(0, "Error")
                    self.operation = ""
                    self.new_number = True
                    return
                result = self.first_number / second_number
            elif self.operation == '%':
                result = self.first_number % second_number

            # Format result
            if result == int(result):
                result = int(result)

            self.display.delete(0, tk.END)
            self.display.insert(0, str(result))
            self.operation = ""
            self.new_number = True

        except ValueError:
            self.display.delete(0, tk.END)
            self.display.insert(0, "Error")
            self.operation = ""
            self.new_number = True


def main():
    """Main function to run the calculator"""
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
