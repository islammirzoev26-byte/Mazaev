import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import json
import os

HISTORY_FILE = "history.json"


class RandomPasswordGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Password Generator")
        self.root.geometry("650x500")

        self.history = []

        self.use_letters = tk.BooleanVar(value=True)
        self.use_digits = tk.BooleanVar(value=True)
        self.use_special = tk.BooleanVar(value=False)

        self.create_widgets()
        self.load_history()

    def create_widgets(self):
        title_label = tk.Label(
            self.root,
            text="Random Password Generator",
            font=("Arial", 16, "bold")
        )
        title_label.pack(pady=10)

        settings_frame = tk.LabelFrame(self.root, text="Настройки пароля", padx=10, pady=10)
        settings_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(settings_frame, text="Длина пароля:").grid(row=0, column=0, sticky="w")

        self.length_slider = tk.Scale(
            settings_frame,
            from_=4,
            to=32,
            orient="horizontal",
            length=250
        )
        self.length_slider.set(12)
        self.length_slider.grid(row=0, column=1, padx=10)

        tk.Checkbutton(
            settings_frame,
            text="Буквы",
            variable=self.use_letters
        ).grid(row=1, column=0, sticky="w")

        tk.Checkbutton(
            settings_frame,
            text="Цифры",
            variable=self.use_digits
        ).grid(row=1, column=1, sticky="w")

        tk.Checkbutton(
            settings_frame,
            text="Спецсимволы",
            variable=self.use_special
        ).grid(row=1, column=2, sticky="w")

        generate_button = tk.Button(
            self.root,
            text="Сгенерировать пароль",
            command=self.generate_password,
            font=("Arial", 11)
        )
        generate_button.pack(pady=10)

        result_frame = tk.Frame(self.root)
        result_frame.pack(fill="x", padx=10)

        tk.Label(result_frame, text="Сгенерированный пароль:").pack(anchor="w")

        self.password_entry = tk.Entry(result_frame, font=("Arial", 12), width=50)
        self.password_entry.pack(fill="x", pady=5)

        history_label = tk.Label(
            self.root,
            text="История генерации",
            font=("Arial", 12, "bold")
        )
        history_label.pack(pady=5)

        self.tree = ttk.Treeview(
            self.root,
            columns=("length", "password"),
            show="headings"
        )
        self.tree.heading("length", text="Длина")
        self.tree.heading("password", text="Пароль")

        self.tree.column("length", width=80, anchor="center")
        self.tree.column("password", width=500)

        self.tree.pack(fill="both", expand=True, padx=10, pady=5)

    def validate_settings(self):
        length = self.length_slider.get()

        if length < 4 or length > 32:
            messagebox.showerror(
                "Ошибка",
                "Длина пароля должна быть от 4 до 32 символов."
            )
            return False

        if not self.use_letters.get() and not self.use_digits.get() and not self.use_special.get():
            messagebox.showerror(
                "Ошибка",
                "Выберите хотя бы один тип символов."
            )
            return False

        return True

    def generate_password(self):
        if not self.validate_settings():
            return

        length = self.length_slider.get()
        symbols = ""

        if self.use_letters.get():
            symbols += string.ascii_letters

        if self.use_digits.get():
            symbols += string.digits

        if self.use_special.get():
            symbols += "!@#$%^&*()-_=+[]{};:,.<>?/"

        password = "".join(random.choice(symbols) for _ in range(length))

        self.password_entry.delete(0, tk.END)
        self.password_entry.insert(0, password)

        record = {
            "length": length,
            "password": password
        }

        self.history.append(record)
        self.update_table()
        self.save_history()

    def update_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for record in self.history:
            self.tree.insert(
                "",
                "end",
                values=(record["length"], record["password"])
            )

    def save_history(self):
        with open(HISTORY_FILE, "w", encoding="utf-8") as file:
            json.dump(self.history, file, ensure_ascii=False, indent=4)

    def load_history(self):
        if os.path.exists(HISTORY_FILE):
            try:
                with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                    self.history = json.load(file)
                self.update_table()
            except json.JSONDecodeError:
                messagebox.showwarning(
                    "Предупреждение",
                    "Файл истории повреждён. История будет начата заново."
                )
                self.history = []


if __name__ == "__main__":
    root = tk.Tk()
    app = RandomPasswordGenerator(root)
    root.mainloop()
