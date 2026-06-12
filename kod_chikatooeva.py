import tkinter as tk
from tkinter import messagebox, ttk


class AdminPortalSystem:

    def __init__(self, root):
        self.root = root
        self.root.title("Информационный портал КЧР")

        # Геометрия интерфейса (компактный размер)
        self.root.geometry("316x216")

        # Сдержанная цветовая палитра (светло-серый, графитовый и приглушенный синий)
        self.BG_MAIN = "#f5f6f8"
        self.BG_CARD = "#ffffff"
        self.TEXT_COLOR = "#2c3e50"
        self.BORDER_COLOR = "#dcdde1"
        self.FONT_MAIN = ("Segoe UI", 7)
        self.FONT_BOLD = ("Segoe UI", 7, "bold")

        self.root.configure(bg=self.BG_MAIN)

        # База данных приложения
        self.appeals = []
        self.questions = []
        self.news = []

        # Настройка системных стилей
        self.setup_system_styles()

        # Лаконичный заголовок
        title_label = tk.Label(
            root,
            text="Официальный портал Администрации КЧР",
            font=self.FONT_BOLD,
            bg=self.BG_MAIN,
            fg=self.TEXT_COLOR,
        )
        title_label.pack(anchor="w", padx=6, pady=4)

        # Компонент вкладок
        self.tabs = ttk.Notebook(root, style="System.TNotebook")
        self.tabs.pack(expand=True, fill="both", padx=6, pady=2)

        self.appeals_tab = tk.Frame(self.tabs, bg=self.BG_MAIN)
        self.questions_tab = tk.Frame(self.tabs, bg=self.BG_MAIN)
        self.news_tab = tk.Frame(self.tabs, bg=self.BG_MAIN)

        self.tabs.add(self.appeals_tab, text=" Обращения ")
        self.tabs.add(self.questions_tab, text=" Вопросы и ответы ")
        self.tabs.add(self.news_tab, text=" Новости ")

        self.build_appeals_tab()
        self.build_questions_tab()
        self.build_news_tab()

        self.load_seed_data()

    def setup_system_styles(self):
        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "System.TNotebook", background=self.BG_MAIN, borderwidth=0
        )
        style.configure(
            "System.TNotebook.Tab",
            background="#e1e4e8",
            foreground=self.TEXT_COLOR,
            font=self.FONT_MAIN,
            borderwidth=1,
            lightcolor=self.BORDER_COLOR,
            darkcolor=self.BORDER_COLOR,
            padding=[6, 2],
        )
        style.map(
            "System.TNotebook.Tab",
            background=[("selected", self.BG_CARD)],
            foreground=[("selected", self.TEXT_COLOR)],
        )

    def create_text_output(self, parent):
        """Создание строгого текстового поля для вывода информации"""
        text_area = tk.Text(
            parent,
            bg=self.BG_CARD,
            fg=self.TEXT_COLOR,
            font=self.FONT_MAIN,
            bd=1,
            relief="solid",
            highlightthickness=0,
            wrap="word",
        )
        text_area.configure(state="disabled")
        return text_area

    def update_text_area(self, text_widget, content_string):
        text_widget.configure(state="normal")
        text_widget.delete("1.0", tk.END)
        text_widget.insert("1.0", content_string)
        text_widget.configure(state="disabled")

    def build_appeals_tab(self):
        # Форма ввода ФИО
        fio_frame = tk.Frame(self.appeals_tab, bg=self.BG_MAIN)
        fio_frame.pack(anchor="w", padx=4, pady=2)

        tk.Label(
            fio_frame,
            text="ФИО заявителя:",
            font=self.FONT_MAIN,
            bg=self.BG_MAIN,
            fg=self.TEXT_COLOR,
        ).pack(side="left")
        self.fio_box = tk.Entry(
            fio_frame,
            width=28,
            font=self.FONT_MAIN,
            bd=1,
            relief="solid",
            bg=self.BG_CARD,
            fg=self.TEXT_COLOR,
        )
        self.fio_box.pack(side="left", padx=4)

        # Форма ввода текста
        self.appeal_text_box = tk.Text(
            self.appeals_tab,
            width=42,
            height=2,
            font=self.FONT_MAIN,
            bd=1,
            relief="solid",
            bg=self.BG_CARD,
            fg=self.TEXT_COLOR,
        )
        self.appeal_text_box.pack(anchor="w", padx=4, pady=2)

        # Сдержанная кнопка действия
        add_btn = tk.Button(
            self.appeals_tab,
            text="Регистрация обращения",
            font=self.FONT_BOLD,
            bg="#0056b3",
            fg="#ffffff",
            activebackground="#004085",
            activeforeground="#ffffff",
            bd=0,
            cursor="hand2",
            padx=6,
            pady=2,
            command=self.on_add_appeal_click,
        )
        add_btn.pack(anchor="w", padx=4, pady=2)

        # Текстовое поле списка
        self.appeals_text_output = self.create_text_output(self.appeals_tab)
        self.appeals_text_output.pack(expand=True, fill="both", padx=4, pady=2)

    def build_questions_tab(self):
        self.questions_text_output = self.create_text_output(self.questions_tab)
        self.questions_text_output.pack(expand=True, fill="both", padx=4, pady=4)

    def build_news_tab(self):
        self.news_text_output = self.create_text_output(self.news_tab)
        self.news_text_output.pack(expand=True, fill="both", padx=4, pady=4)

    def load_seed_data(self):
        # Официальное содержание
        self.appeals.append(
            (
                "Иванов И.И.",
                "Заявление о необходимости проведения ремонтных работ дорожного покрытия по ул. Ленина.",
            )
        )
        self.appeals.append(
            (
                "Сидоров К.П.",
                "Обращение по вопросу нестабильного электроснабжения в жилом секторе.",
            )
        )
        self.questions.append(
            (
                "Порядок получения социальных субсидий.",
                "Гражданам необходимо направить пакет документов в территориальный отдел МФЦ либо в Министерство труда и социального развития КЧР.",
            )
        )
        self.news.append(
            (
                "Празднование Дня города",
                "В столице республики успешно завершились запланированные праздничные и общественные мероприятия.",
            )
        )

        self.refresh_appeals()
        self.refresh_questions()
        self.refresh_news()

    def refresh_appeals(self):
        content = ""
        for i, (fio, text) in enumerate(self.appeals, 1):
            content += f"Регистрационный номер: №{i}\nЗаявитель: {fio}\nСодержание: {text}\n"
            content += "--------------------------------------------------\n"
        self.update_text_area(self.appeals_text_output, content)

    def refresh_questions(self):
        content = ""
        for i, (q, a) in enumerate(self.questions, 1):
            content += f"Вопрос {i}: {q}\nРазъяснение: {a}\n"
            content += "--------------------------------------------------\n"
        self.update_text_area(self.questions_text_output, content)

    def refresh_news(self):
        content = ""
        for title, body in self.news:
            content += f"Официальная сводка: {title}\n{body}\n"
            content += "==================================================\n"
        self.update_text_area(self.news_text_output, content)

    def on_add_appeal_click(self):
        fio = self.fio_box.get().strip()
        text = self.appeal_text_box.get("1.0", "end-1c").strip()

        if fio and text:
            self.appeals.append((fio, text))
            self.refresh_appeals()
            self.fio_box.delete(0, tk.END)
            self.appeal_text_box.delete("1.0", tk.END)
        else:
            messagebox.showwarning(
                "Системное уведомление",
                "Все обязательные поля формы должны быть заполнены.",
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = AdminPortalSystem(root)
    root.mainloop()