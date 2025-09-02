from tkinter import Tk, Button, StringVar, Entry

class Calculator:
    def __init__(self, master):
        self.master = master
        master.title("Calculator")

        self.result_var = StringVar()
        self.entry = Entry(master, textvariable=self.result_var, width=16, font=('Arial', 24), bd=5, insertwidth=4, bg="powder blue", justify='right')
        self.entry.grid(row=0, column=0, columnspan=4)

        self.create_buttons()

    def create_buttons(self):
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('C', 4, 1), ('=', 4, 2), ('+', 4, 3)
        ]

        for (text, row, col) in buttons:
            Button(self.master, text=text, padx=20, pady=20, font=('Arial', 18), command=lambda t=text: self.on_button_click(t)).grid(row=row, column=col)

    def on_button_click(self, char):
        if char == 'C':
            self.result_var.set("")
        elif char == '=':
            try:
                result = eval(self.result_var.get().replace('×', '*').replace('÷', '/'))
                self.result_var.set(result)
            except Exception as e:
                self.result_var.set("Error")
        else:
            current_text = self.result_var.get()
            self.result_var.set(current_text + char)

if __name__ == "__main__":
    root = Tk()
    calculator = Calculator(root)
    root.mainloop()