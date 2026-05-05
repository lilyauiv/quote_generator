import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import random

class QuoteGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Quote Generator")
        self.root.geometry("750x550")

        self.history_file = "quote_history.json"
        self.quotes = self.load_quotes()
        self.history = self.load_history()

        self.create_widgets()
        self.update_history_display()

    def load_quotes(self):
        return [
            {"text": "Будь изменением, которое хочешь видеть в мире.", "author": "Махатма Ганди", "topic": "мотивация"},
            {"text": "Жизнь — это то, что с тобой происходит, пока ты строишь планы.", "author": "Джон Леннон", "topic": "жизнь"},
            {"text": "Не важно, как медленно ты идёшь, главное — не останавливаться.", "author": "Конфуций", "topic": "мотивация"},
            {"text": "Сложности должны сделать тебя лучше, но не озлобленнее.", "author": "Райан Холидей", "topic": "мудрость"},
            {"text": "Начинай делать то, что нужно, затем — то, что возможно, и внезапно ты сделаешь невозможное.", "author": "Франциск Ассизский", "topic": "мотивация"},
        ]

    def create_widgets(self):
        input_frame = ttk.LabelFrame(self.root, text="Генератор цитат", padding=10)
        input_frame.pack(fill=tk.X, padx=10, pady=5)

        self.generate_btn = ttk.Button(input_frame, text="Сгенерировать цитату", command=self.generate_quote)
        self.generate_btn.pack(pady=5)

        self.quote_label = tk.Label(input_frame, text="Нажмите кнопку, чтобы увидеть мудрость", wraplength=650, font=("Arial", 10), justify="center")
        self.quote_label.pack(pady=10)

        # Добавление новой цитаты
        add_frame = ttk.LabelFrame(self.root, text="Добавить свою цитату", padding=10)
        add_frame.pack(fill=tk.X, padx=10, pady=5)

        ttk.Label(add_frame, text="Текст:").grid(row=0, column=0, sticky=tk.W)
        self.new_text = ttk.Entry(add_frame, width=60)
        self.new_text.grid(row=0, column=1, padx=5, pady=2)

        ttk.Label(add_frame, text="Автор:").grid(row=1, column=0, sticky=tk.W)
        self.new_author = ttk.Entry(add_frame, width=30)
        self.new_author.grid(row=1, column=1, padx=5, pady=2, sticky=tk.W)

        ttk.Label(add_frame, text="Тема:").grid(row=2, column=0, sticky=tk.W)
        self.new_topic = ttk.Entry(add_frame, width=30)
        self.new_topic.grid(row=2, column=1, padx=5, pady=2, sticky=tk.W)

        ttk.Button(add_frame, text="Добавить цитату", command=self.add_quote).grid(row=3, column=0, columnspan=2, pady=5)

        # Фильтры
        filter_frame = ttk.LabelFrame(self.root, text="Фильтрация истории", padding=10)
        filter_frame.pack(fill=tk.X, padx=10, pady=5)

        ttk.Label(filter_frame, text="Автор:").grid(row=0, column=0)
        self.filter_author = ttk.Entry(filter_frame, width=20)
        self.filter_author.grid(row=0, column=1, padx=5)

        ttk.Label(filter_frame, text="Тема:").grid(row=0, column=2)
        self.filter_topic = ttk.Entry(filter_frame, width=20)
        self.filter_topic.grid(row=0, column=3, padx=5)

        ttk.Button(filter_frame, text="Применить фильтр", command=self.filter_history).grid(row=0, column=4, padx=10)
        ttk.Button(filter_frame, text="Сбросить", command=self.reset_filter).grid(row=0, column=5)

        # История
        history_frame = ttk.LabelFrame(self.root, text="История цитат", padding=10)
        history_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.history_listbox = tk.Listbox(history_frame, height=10)
        self.history_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scroll = ttk.Scrollbar(history_frame, orient=tk.VERTICAL, command=self.history_listbox.yview)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.history_listbox.config(yscrollcommand=scroll.set)

        self.clear_btn = ttk.Button(self.root, text="Очистить историю", command=self.clear_history)
        self.clear_btn.pack(pady=5)

    def generate_quote(self):
        choice = random.choice(self.quotes)
        quote_str = f'"{choice["text"]}" — {choice["author"]} [{choice["topic"]}]'
        self.quote_label.config(text=quote_str)

        self.history.append(choice)
        self.save_history()
        self.update_history_display()

    def add_quote(self):
        text = self.new_text.get().strip()
        author = self.new_author.get().strip()
        topic = self.new_topic.get().strip()

        if not text or not author or not topic:
            messagebox.showwarning("Ошибка", "Заполните все поля!")
            return

        new_quote = {"text": text, "author": author, "topic": topic}
        self.quotes.append(new_quote)
        self.new_text.delete(0, tk.END)
        self.new_author.delete(0, tk.END)
        self.new_topic.delete(0, tk.END)
        messagebox.showinfo("Успех", "Цитата добавлена в библиотеку!")

    def update_history_display(self, history_data=None):
        self.history_listbox.delete(0, tk.END)
        if history_data is None:
            history_data = self.history
        for q in history_data:
            self.history_listbox.insert(tk.END, f'{q["text"][:60]} — {q["author"]} [{q["topic"]}]')

    def filter_history(self):
        author = self.filter_author.get().strip().lower()
        topic = self.filter_topic.get().strip().lower()

        filtered = []
        for q in self.history:
            if author and author not in q["author"].lower():
                continue
            if topic and topic not in q["topic"].lower():
                continue
            filtered.append(q)
        self.update_history_display(filtered)

    def reset_filter(self):
        self.filter_author.delete(0, tk.END)
        self.filter_topic.delete(0, tk.END)
        self.update_history_display()

    def clear_history(self):
        if messagebox.askyesno("Подтверждение", "Очистить всю историю?"):
            self.history = []
            self.save_history()
            self.update_history_display()

    def load_history(self):
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except:
                return []
        return []

    def save_history(self):
        with open(self.history_file, "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    root = tk.Tk()
    app = QuoteGenerator(root)
    root.mainloop()