# chat_ui.py
import tkinter as tk
from app.chat_logic import get_response

class ChatApp:
    def __init__(self, root):
        self.root = root
        self.root.title("چت جی پی تی فارسی")
        self.root.geometry("400x500")
        
        self.chat_window = tk.Text(root, bd=1, bg="lightyellow", width=50, height=20)
        self.chat_window.pack(padx=10, pady=10)
        self.chat_window.config(state=tk.DISABLED)
        
        self.entry_box = tk.Entry(root, bd=1, width=40)
        self.entry_box.pack(side=tk.LEFT, padx=10, pady=10)
        
        self.send_button = tk.Button(root, text="ارسال", command=self.send_message)
        self.send_button.pack(side=tk.RIGHT, padx=10, pady=10)
        
    def send_message(self):
        user_msg = self.entry_box.get()
        if user_msg:
            self._insert_message(f"شما: {user_msg}")
            bot_response = get_response(user_msg)
            self._insert_message(f"ربات: {bot_response}")
            self.entry_box.delete(0, tk.END)
    
    def _insert_message(self, message):
        self.chat_window.config(state=tk.NORMAL)
        self.chat_window.insert(tk.END, message + "\n")
        self.chat_window.config(state=tk.DISABLED)
        self.chat_window.see(tk.END)
