import tkinter as tk
from tkinter import messagebox, Listbox, END
import requests
import json
import os

# Файл для хранения избранных пользователей
FAVORITES_FILE = 'favorites.json'

def load_favorites():
    """Замените существующие избранные пользователи"""
    if os.path.exists(FAVORITES_FILE):
        with open(FAVORITES_FILE, 'r') as f:
            return json.load(f)
    return []

def save_favorites(favorites):
    """Сохраните избранные пользователи в JSON файл"""
    with open(FAVORITES_FILE, 'w') as f:
        json.dump(favorites, f)

def search_user():
    """Поиск пользователя по имени в GitHub"""
    username = entry.get()
    if not username:
        messagebox.showerror("Ошибка", "Поле поиска не должно быть пустым.")
        return
    
    url = f'https://api.github.com/users/{username}'
    response = requests.get(url)

    if response.status_code == 200:
        user_data = response.json()
        result_list.delete(0, END)  # Очищаем предыдущие результаты
        result_list.insert(END, f"Имя: {user_data['name']}")
        result_list.insert(END, f"Пользователь: {user_data['login']}")
        result_list.insert(END, f"Ссылка на профиль: {user_data['html_url']}")
        result_list.insert(END, f"Количество подписчиков: {user_data['followers']}")
        
        # Кнопка "Добавить в избранное"
        add_button.config(state=tk.NORMAL)

    else:
        messagebox.showerror("Ошибка", "Пользователь не найден.")

def add_to_favorites():
    """Добавление пользователя в избранные"""
    user_details = result_list.get(0, END)
    
    if len(user_details) > 0:
        username = user_details[1].split(":", 1)[1].strip()
        favorites = load_favorites()
        if username not in favorites:
            favorites.append(username)
            save_favorites(favorites)
            messagebox.showinfo("Успех", f"{username} добавлен в избранное.")
        else:
            messagebox.showwarning("Предупреждение", f"{username} уже в избранном.")

# Создание основного окна
root = tk.Tk()
root.title("GitHub User Finder")

# Поле ввода для поиска пользователя GitHub
entry = tk.Entry(root, width=50)
entry.pack(pady=10)

# Кнопка поиска
search_button = tk.Button(root, text="Поиск", command=search_user)
search_button.pack(pady=5)

# Список для отображения результатов поиска
result_list = Listbox(root, width=50, height=10)
result_list.pack(pady=10)

# Кнопка для добавления в избранное
add_button = tk.Button(root, text="Добавить в избранное", command=add_to_favorites, state=tk.DISABLED)
add_button.pack(pady=5)

# Запуск основного цикла приложения
root.mainloop()