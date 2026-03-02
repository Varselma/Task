import customtkinter as ctk
from tkinter import messagebox
import json
import os

# Configuration de l'apparence
ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Thèmes: "blue" (standard), "green", "dark-blue"

class TodoApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Varselma Task Pro")
        self.geometry("600x450")
        self.filename = "tasks.json"

        # --- Mise en page (Grid) ---
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Zone d'entrée
        self.entry_task = ctk.CTkEntry(self, placeholder_text="Entrez une tâche...", width=350)
        self.entry_task.grid(row=0, column=0, padx=20, pady=20, sticky="ew")

        self.button_add = ctk.CTkButton(self, text="Ajouter", command=self.add_task)
        self.button_add.grid(row=0, column=1, padx=20, pady=20)

        # Liste des tâches (Scrollable Frame pour plus de modernité)
        self.listbox_tasks = tk_listbox_proxy = ctk.CTkTextbox(self, width=500, height=200)
        # Note: CustomTkinter n'a pas de Listbox native identique à tkinter. 
        # On utilise une Listbox classique stylisée ou une ScrollableFrame.
        # Pour rester simple et proche de ton code, voici une Listbox intégrée :
        
        import tkinter as tk # On garde le widget listbox mais dans un container CTK
        self.listbox_tasks = tk.Listbox(
            self, 
            bg="#2b2b2b", 
            fg="white", 
            selectbackground="#1f538d", 
            borderwidth=0, 
            font=("Roboto", 12)
        )
        self.listbox_tasks.grid(row=1, column=0, columnspan=2, padx=20, pady=10, sticky="nsew")

        # Boutons d'action
        self.button_complete = ctk.CTkButton(self, text="Compléter tâche", fg_color="green", hover_color="#006400", command=self.complete_task)
        self.button_complete.grid(row=2, column=0, padx=20, pady=10, sticky="ew")

        self.button_delete = ctk.CTkButton(self, text="Supprimer tâche", fg_color="#a30d0d", hover_color="#7a0a0a", command=self.delete_task)
        self.button_delete.grid(row=2, column=1, padx=20, pady=10, sticky="ew")

        # Chargement initial
        self.load_tasks()

    def save_tasks(self):
        """Sauvegarde le contenu de la listbox dans un fichier JSON."""
        tasks = self.listbox_tasks.get(0, tk.END)
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(list(tasks), f, indent=4)

    def load_tasks(self):
        """Charge les tâches depuis le fichier JSON au démarrage."""
        if os.path.exists(self.filename):
            with open(self.filename, "r", encoding="utf-8") as f:
                tasks = json.load(f)
                for task in tasks:
                    self.listbox_tasks.insert(tk.END, task)

    def add_task(self):
        task = self.entry_task.get()
        if task != "":
            self.listbox_tasks.insert(tk.END, task)
            self.entry_task.delete(0, tk.END)
            self.save_tasks()
        else:
            messagebox.showwarning("Entrée vide", "Veuillez entrer une tâche.")

    def delete_task(self):
        try:
            index = self.listbox_tasks.curselection()[0]
            self.listbox_tasks.delete(index)
            self.save_tasks()
        except IndexError:
            messagebox.showwarning("Sélection invalide", "Veuillez sélectionner une tâche à supprimer.")

    def complete_task(self):
        try:
            index = self.listbox_tasks.curselection()[0]
            task = self.listbox_tasks.get(index)
            if " - Terminé" not in task:
                self.listbox_tasks.delete(index)
                self.listbox_tasks.insert(tk.END, f"{task} - Terminé")
                self.save_tasks()
        except IndexError:
            messagebox.showwarning("Sélection invalide", "Veuillez sélectionner une tâche à compléter.")

if __name__ == "__main__":
    app = TodoApp()
    app.mainloop()