# main.py (обновлённая версия — добавляем игровой экран)

import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
from game_logic import load_questions, Question  # ← подключаем логику

class MillionaireApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Кто хочет стать миллионером?")
        self.root.geometry("800x600")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=800, height=600, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.bg_image = self.load_background("assets/background.jpg")
        if self.bg_image:
            self.canvas.create_image(0, 0, anchor="nw", image=self.bg_image)
        else:
            self.canvas.configure(bg="#0a0f25")

        self.show_main_menu()

    def load_background(self, filename):
        """Пытается загрузить фон из assets/ или из корня."""
        search_paths = [
            os.path.join("assets", filename),
            filename
        ]
        for path in search_paths:
            if os.path.isfile(path):
                try:
                    image = Image.open(path)
                    image = image.resize((800, 600), Image.Resampling.LANCZOS)
                    return ImageTk.PhotoImage(image)
                except Exception as e:
                    print(f"❌ Не удалось загрузить {path}: {e}")
                    continue
        print(f"⚠️ Фон не найден: {filename}")
        return None

    def show_main_menu(self):
        self.canvas.delete("all")
        if self.bg_image:
            self.canvas.create_image(0, 0, anchor="nw", image=self.bg_image)
        else:
            self.canvas.configure(bg="#0a0f25")

        self.canvas.create_text(
            400, 100,
            text="Кто хочет стать миллионером?",
            font=("Arial", 34, "bold"),
            fill="gold",
            justify="center",
            anchor="center"
        )

        play_btn = tk.Button(
            self.canvas,
            text="Играть",
            font=("Arial", 18, "bold"),
            width=12,
            height=2,
            bg="#ffcc00",
            fg="black",
            activebackground="#e6b800",
            bd=2,
            relief="raised",
            command=self.start_game
        )
        self.canvas.create_window(400 - 110, 240, window=play_btn, anchor="center")

        exit_btn = tk.Button(
            self.canvas,
            text="Выход",
            font=("Arial", 18, "bold"),
            width=12,
            height=2,
            bg="#d9534f",
            fg="white",
            activebackground="#c9302c",
            bd=2,
            relief="raised",
            command=self.confirm_exit
        )
        self.canvas.create_window(400 + 110, 240, window=exit_btn, anchor="center")

        self.canvas.create_text(
            400, 320,
            text="Правила игры:",
            font=("Arial", 14, "bold"),
            fill="white",
            anchor="center"
        )

        self.canvas.create_rectangle(100, 340, 700, 520, fill="#0a0f25", outline="#1e3a5f", width=2)

        rules_text = (
            "• Вам будет задано 15 вопросов разной сложности.\n"
            "• Каждый вопрос имеет 4 варианта ответа — только один правильный.\n"
            "• За каждый правильный ответ вы продвигаетесь по шкале выигрыша.\n"
            "• После 5 и 10 вопросов фиксируются несгораемые суммы: 1 000 и 32 000 рублей.\n"
            "• При неправильном ответе игра завершается, и вы получаете последнюю несгораемую сумму.\n"
            "• У вас есть 3 подсказки: «50 на 50», «Звонок другу», «Помощь зала».\n"
            "• Цель — дойти до 15 вопроса и выиграть 1 000 000 рублей!"
        )

        text_widget = tk.Text(
            self.canvas,
            bg="#0a0f25",
            fg="white",
            font=("Arial", 10),
            wrap=tk.WORD,
            bd=0,
            highlightthickness=0,
            relief="flat",
            width=60,
            height=7
        )
        text_widget.insert(tk.END, rules_text)
        text_widget.config(state="disabled")
        self.canvas.create_window(400, 430, window=text_widget, anchor="center")

    # ================= ИГРОВОЙ ЭКРАН =================
    def start_game(self):
        """Запуск игры: загрузка вопросов и показ первого."""
        try:
            self.questions = load_questions()
            if len(self.questions) < 15:
                messagebox.showwarning("Ошибка", f"Недостаточно вопросов! Нужно 15, есть {len(self.questions)}.")
                return
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить вопросы:\n{e}")
            return

        self.current_question_index = 0
        self.used_hints = set()
        self.guaranteed_prize = 0
        self.PRIZE_TIERS = [
            100, 200, 300, 500, 1000,
            2000, 4000, 8000, 16000, 32000,
            64000, 125000, 250000, 500000, 1000000
        ]
        self.SAFE_LEVELS = {5: 1000, 10: 32000}

        self.show_game_screen()

    def show_game_screen(self):
        """Отображает игровой экран."""
        self.canvas.delete("all")

        # Фон для игры (можно использовать отдельный файл)
        # game_bg = self.load_background("assets/game_background.jpg") or self.bg_image
        # if game_bg:
        #     self.canvas.create_image(0, 0, anchor="nw", image=game_bg)
        # else:
        #     self.canvas.configure(bg="#0a0f25")
        # Загружаем и сохраняем фон как атрибут
        self.game_bg_image = self.load_background("game_background.jpg")
        if not self.game_bg_image:
            self.game_bg_image = self.load_background("background.jpg")
        if not self.game_bg_image:
            self.game_bg_image = self.bg_image  # fallback на главный фон

        # Создаём изображение — важно: используем self.game_bg_image (сохранённую ссылку)
        if self.game_bg_image:
            self.canvas.create_image(0, 0, anchor="nw", image=self.game_bg_image)
        else:
            self.canvas.configure(bg="#0a0f25")


        current_q = self.questions[self.current_question_index]

        # Вопрос
        self.canvas.create_text(
            400, 80,
            text=current_q.question,
            font=("Arial", 18, "bold"),
            fill="white",
            width=600,  # ограничение ширины для переноса
            justify="center",
            anchor="center"
        )

        # Кнопки ответов (A, B, C, D)
        options = ["A", "B", "C", "D"]
        y_pos = 480
        for i, (opt, text) in enumerate(zip(options, current_q.options)):
            x_pos = 150 + i * 130  # равномерно распределяем
            btn = tk.Button(
                self.canvas,
                text=f"{opt}: {text}",
                font=("Arial", 12),
                width=14,
                height=2,
                bg="#2c4a70",
                fg="white",
                activebackground="#3a5a80",
                command=lambda idx=i: self.on_answer_selected(idx)
            )
            self.canvas.create_window(x_pos, y_pos, window=btn, anchor="center")

        # Шкала выигрыша (справа)
        self.draw_prize_scale()

        # Подсказки (слева)
        self.draw_hint_buttons()
        # Временная отладка
        print("Попытка загрузить game_background.jpg...")
        game_bg = self.load_background("game_background.jpg")
        print("game_bg =", "OK" if game_bg else "None")

    def draw_prize_scale(self):
        """Рисует вертикальную шкалу выигрыша справа."""
        x = 700
        y_start = 100
        step = 30

        for i, prize in enumerate(reversed(self.PRIZE_TIERS)):
            level = 14 - i  # индекс уровня (0–14)
            is_current = (level == self.current_question_index)
            is_safe = level + 1 in self.SAFE_LEVELS and level >= self.current_question_index

            color = "gold" if is_current else ("lightgreen" if is_safe else "white")
            bold = "bold" if is_current else "normal"

            text = f"{prize:,} ₽"
            self.canvas.create_text(
                x, y_start + i * step,
                text=text,
                font=("Arial", 10, bold),
                fill=color,
                anchor="w"
            )

    def draw_hint_buttons(self):
        """Кнопки подсказок слева."""
        hints = [("50/50", "hint_50"), ("Звонок другу", "hint_call"), ("Помощь зала", "hint_audience")]
        y_start = 150
        for i, (text, cmd_name) in enumerate(hints):
            if cmd_name not in self.used_hints:
                btn = tk.Button(
                    self.canvas,
                    text=text,
                    font=("Arial", 10),
                    width=12,
                    height=1,
                    bg="#5a3a0a",
                    fg="gold",
                    activebackground="#7a5a1a",
                    command=lambda c=cmd_name: self.use_hint(c)
                )
                self.canvas.create_window(80, y_start + i * 40, window=btn, anchor="center")

    def on_answer_selected(self, answer_index):
        """Обработка выбора ответа."""
        current_q = self.questions[self.current_question_index]
        is_correct = current_q.is_correct(answer_index)

        # Обновление несгораемой суммы
        if self.current_question_index + 1 in self.SAFE_LEVELS:
            self.guaranteed_prize = self.SAFE_LEVELS[self.current_question_index + 1]

        if is_correct:
            if self.current_question_index == 14:  # последний вопрос
                self.show_victory()
            else:
                self.current_question_index += 1
                # Показ пояснения, затем следующий вопрос
                self.show_explanation(current_q.explanation, correct=True)
        else:
            self.show_defeat()

    def show_explanation(self, explanation, correct):
        """Показывает пояснение после ответа."""
        msg = f"{'Правильно!' if correct else 'Неверно.'}\n\n{explanation}"
        messagebox.showinfo("Пояснение", msg)
        if correct and self.current_question_index <= 14:
            self.show_game_screen()

    def show_defeat(self):
        """Игрок проиграл."""
        final_prize = self.guaranteed_prize
        messagebox.showwarning("Игра окончена", f"Вы уходите с {final_prize:,} рублей.")
        self.show_main_menu()

    def show_victory(self):
        """Игрок выиграл 1 000 000!"""
        messagebox.showinfo("Поздравляем!", "Вы стали миллионером!\nВы выиграли 1 000 000 рублей!")
        self.show_main_menu()

    def use_hint(self, hint_type):
        """Заглушка для подсказок (реализуем позже)."""
        self.used_hints.add(hint_type)
        messagebox.showinfo("Подсказка", f"Вы использовали: {hint_type.replace('_', ' ')}")
        self.show_game_screen()  # обновить экран (скрыть кнопку)

    def confirm_exit(self):
        answer = messagebox.askyesno("Выход", "Вы действительно хотите выйти?")
        if answer:
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = MillionaireApp(root)
    root.mainloop()