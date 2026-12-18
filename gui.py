"""Графический интерфейс (tkinter) генератора персонажей."""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from character import RACES, CLASSES, generate

ANY = "Случайно"


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Генератор персонажей")
        self.geometry("520x470")
        self.current = None

        top = ttk.Frame(self, padding=10)
        top.pack(fill="x")
        ttk.Label(top, text="Раса:").grid(row=0, column=0, sticky="w")
        self.race = ttk.Combobox(top, values=[ANY] + list(RACES), state="readonly", width=14)
        self.race.set(ANY)
        self.race.grid(row=0, column=1, padx=5)
        ttk.Label(top, text="Класс:").grid(row=0, column=2, sticky="w")
        self.cls = ttk.Combobox(top, values=[ANY] + list(CLASSES), state="readonly", width=14)
        self.cls.set(ANY)
        self.cls.grid(row=0, column=3, padx=5)
        ttk.Label(top, text="Уровень:").grid(row=1, column=0, sticky="w", pady=5)
        self.level = tk.Spinbox(top, from_=1, to=20, width=5)
        self.level.grid(row=1, column=1, sticky="w", padx=5)

        btns = ttk.Frame(self, padding=(10, 0))
        btns.pack(fill="x")
        ttk.Button(btns, text="Сгенерировать", command=self.on_generate).pack(side="left")
        ttk.Button(btns, text="Сохранить…", command=self.on_save).pack(side="left", padx=5)

        self.out = tk.Text(self, font=("Courier New", 11), wrap="word", state="disabled")
        self.out.pack(fill="both", expand=True, padx=10, pady=10)

    def on_generate(self):
        try:
            race = None if self.race.get() == ANY else self.race.get()
            cls = None if self.cls.get() == ANY else self.cls.get()
            self.current = generate(race, cls, int(self.level.get()))
        except ValueError as err:
            messagebox.showerror("Ошибка", str(err))
            return
        self.out.config(state="normal")
        self.out.delete("1.0", "end")
        self.out.insert("end", self.current.to_text())
        self.out.config(state="disabled")

    def on_save(self):
        if self.current is None:
            messagebox.showinfo("Нет данных", "Сначала сгенерируйте персонажа.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON", "*.json")])
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(self.current.to_json())


if __name__ == "__main__":
    App().mainloop()
