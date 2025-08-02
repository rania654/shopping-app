"""Build a simple shopping cart app using Tkinter that:
Lets users input an item name.
Lets them select the quantity via a Spinbox.
Adds items to a Listbox (like a cart).
Includes Checkboxes for applying discounts.
Saves the order to a file upon clicking Checkout."""

import tkinter as tk
from tkinter import filedialog

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Shopping App")
        self.geometry("500x500")

        def insert_item(self):
            label = self.label.get()
            label.insert(tk.END, label)
        
        def submit(self):
            pass


        self.label = tk.Label(self, text="Enter item name:")
        self.label.place(relx=0.1,rely=0.1)
        self.entry = tk.Entry(self,)
        self.entry.place(relx=0.2,rely=0.1)

        self.spinbox = tk.Spinbox(self, from_=1, to=10)
        self.spinbox.place(rely=0.2, relx=0.1)

        self.add = tk.Button(self, text="Add item(s)", command=insert_item)
        self.add.place(rely=0.28,relx=0.1,relwidth=1)

        self.listbox = tk.Listbox(self, height=5)
        self.listbox.place(rely=0.3, relx=0.1)

        self.label2 = tk.Label(self, text="Select your discount:")
        self.label2.place(rely=0.4, relx=0.1)
        self.checkbox = tk.Checkbutton(self, text="10%")
        self.checkbox.place(rely=0.5, relx=0.1)
        self.checkbox = tk.Checkbutton(self, text="20%")
        self.checkbox.place(rely=0.5, relx=0.2)
        self.checkbox = tk.Checkbutton(self, text="Buy one get one free")
        self.checkbox.place(rely=0.5, relx=0.3)

        self.submit = tk.Button(self, text="Submit", command=submit)
        self.submit.place(rely=0.6,relx=0.1)

app = App()
app.mainloop()