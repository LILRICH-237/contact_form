import tkinter as tk
from tkinter import messagebox, Menu
import csv
import os
import platform
import subprocess

class ContactForm(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Contact Form")
        self.geometry("500x300")
        self.configure(bg="#f0f0f0")  # Light gray background
        self.resizable(False, False)
        
        # Create widgets
        self.create_widgets()
        # Create menu
        self.create_menu()

    def create_menu(self):
        menubar = Menu(self)
        file_menu = Menu(menubar, tearoff=0)
        file_menu.add_command(label="View Contacts", command=self.view_contacts)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.destroy)
        menubar.add_cascade(label="File", menu=file_menu)
        self.config(menu=menubar)

    def create_widgets(self):
        # Form fields configuration
        fields = [
            ("Full Name", "name"),
            ("Email Address", "email"),
            ("Phone Number", "phone"),
            ("Address", "address")
        ]
        
        self.entries = {}
        
        # Create labels and entries
        for i, (label, key) in enumerate(fields):
            frame = tk.Frame(self, bg="#f0f0f0")
            frame.grid(row=i, column=0, sticky="ew", padx=20, pady=5)
            
            lbl = tk.Label(frame, text=label, bg="#f0f0f0", width=12, anchor="e")
            lbl.pack(side="left", padx=(0, 10))
            
            ent = tk.Entry(frame, width=40, bg="white", relief="solid", bd=1)
            ent.pack(side="left", fill="x", expand=True)
            self.entries[key] = ent

        # Button frame
        button_frame = tk.Frame(self, bg="#f0f0f0")
        button_frame.grid(row=len(fields), column=0, pady=20)
        
        submit_btn = tk.Button(
            button_frame, 
            text="Submit", 
            command=self.submit,
            bg="#4CAF50",  # Green color
            fg="white",
            width=10,
            relief="flat"
        )
        submit_btn.pack(side="left", padx=10)
        
        clear_btn = tk.Button(
            button_frame, 
            text="Clear", 
            command=self.clear,
            bg="#f44336",  # Red color
            fg="white",
            width=10,
            relief="flat"
        )
        clear_btn.pack(side="left", padx=10)

    def clear(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

    def submit(self):
        # Validate and collect data
        data = {}
        for key, entry in self.entries.items():
            value = entry.get().strip()
            if not value:
                messagebox.showerror("Error", f"Please fill in the {key.replace('_', ' ')} field")
                return
            data[key] = value

        # Save to CSV
        filename = "contacts.csv"
        file_exists = os.path.isfile(filename)
        
        try:
            with open(filename, 'a', newline='') as file:
                writer = csv.writer(file)
                if not file_exists:
                    writer.writerow(["Full Name", "Email Address", "Phone Number", "Address"])
                writer.writerow([data['name'], data['email'], data['phone'], data['address']])
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save contact: {str(e)}")
            return
        
        messagebox.showinfo("Success", "Contact saved successfully!")
        self.clear()

    def view_contacts(self):
        filename = "contacts.csv"
        if not os.path.exists(filename):
            messagebox.showinfo("Information", "No contacts saved yet")
            return
            
        try:
            if platform.system() == 'Windows':
                os.startfile(filename)
            elif platform.system() == 'Darwin':  # macOS
                subprocess.run(['open', filename])
            else:  # Linux
                subprocess.run(['xdg-open', filename])
        except Exception as e:
            messagebox.showerror("Error", f"Could not open file: {str(e)}")

if __name__ == "__main__":
    app = ContactForm()
    app.mainloop()