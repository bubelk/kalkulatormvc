import tkinter as tk
from tkinter import ttk, messagebox


class KwadratModel:
    def oblicz(self, liczba):
        if not isinstance(liczba, int):
            raise ValueError("Podaj liczbę całkowitą")
        return liczba * liczba


class KwadratView:
    def __init__(self, root):
        self.root = root
        root.title("Kwadrat liczby")

        self.entry = ttk.Entry(root, width=20)
        self.entry.pack(pady=10)

        self.button = ttk.Button(root, text="Oblicz")
        self.button.pack(pady=5)

        self.label = ttk.Label(root, text="Wynik: ")
        self.label.pack(pady=10)

    def ustaw_wynik(self, tekst):
        self.label.config(text=f"Wynik: {tekst}")

    def wyczysc_pole(self):
        self.entry.delete(0, tk.END)

    def pokaz_blad(self, komunikat):
        messagebox.showerror("Błąd", komunikat)


class KwadratController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.view.button.config(command=self.obsluz_oblicz)

    def obsluz_oblicz(self):
        tekst = self.view.entry.get()
        try:
            liczba = int(tekst)
            wynik = self.model.oblicz(liczba)
            self.view.ustaw_wynik(wynik)
        except ValueError:
            self.view.pokaz_blad("Wprowadź liczbę całkowitą")
            self.view.wyczysc_pole()


if __name__ == "__main__":
    root = tk.Tk()
    model = KwadratModel()
    view = KwadratView(root)
    controller = KwadratController(model, view)
    root.mainloop()