# main.py
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import random
from game_logic import load_questions

class MillionaireApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Кто хочет стать миллионером?")
        self.root.geometry("800x600")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=800, height=600, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.bg_image = self.load_background("background.jpg")
        if self.bg_image:
            self.canvas.create_image(0, 0, anchor="nw", image=self.bg_image)
        else:
            self.canvas.create_rectangle(0, 0, 800, 600, fill="#0a0f25", outline="")

        self.show_main_menu()

    def load_background(self, filename):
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
                    print(f"⚠️ Ошибка загрузки {path}: {e}")
                    continue
        print(f"❌ Фон не найден: {filename}")
        return None

    def create_clickable_text_button(self, x, y, text, bg="#2c4a70", fg="white", font=("Arial", 11), width_px=140, command=None):
        """Создаёт кликабельную текстовую кнопку с фоном."""
        left = x - width_px // 2
        right = x + width_px // 2
        top = y - 22
        bottom = y + 22

        rect = self.canvas.create_rectangle(left, top, right, bottom, fill=bg, outline="#1e3a5f", width=1)
        txt = self.canvas.create_text(
            x, y,
            text=text,
            font=font,
            fill=fg,
            justify="center",
            width=width_px
        )
        if command:
            self.canvas.tag_bind(rect, "<Button-1>", lambda e, c=command: c())
            self.canvas.tag_bind(txt, "<Button-1>", lambda e, c=command: c())
        return rect, txt

    def show_main_menu(self):
        self.canvas.delete("all")
        bg = self.load_background("background.jpg") or self.bg_image
        if bg:
            self.canvas.create_image(0, 0, anchor="nw", image=bg)
            self.bg_image = bg
        else:
            self.canvas.create_rectangle(0, 0, 800, 600, fill="#0a0f25", outline="")

        self.canvas.create_text(
            400, 100,
            text="Кто хочет стать миллионером?",
            font=("Arial", 34, "bold"),
            fill="gold",
            justify="center",
            anchor="center"
        )

        self.create_clickable_text_button(
            400 - 110, 240, "Играть", bg="#ffcc00", fg="black", font=("Arial", 16, "bold"), width_px=160,
            command=self.start_game
        )
        self.create_clickable_text_button(
            400 + 110, 240, "Выход", bg="#d9534f", fg="white", font=("Arial", 16, "bold"), width_px=160,
            command=self.confirm_exit
        )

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

    def start_game(self):
        """Показывает выбор темы перед началом игры."""
        self.show_theme_selection()

    def show_theme_selection(self):
        """Экран выбора темы."""
        self.canvas.delete("all")
        bg = self.load_background("background.jpg") or self.bg_image
        if bg:
            self.canvas.create_image(0, 0, anchor="nw", image=bg)
            self.bg_image = bg
        else:
            self.canvas.create_rectangle(0, 0, 800, 600, fill="#0a0f25", outline="")

        self.canvas.create_text(
            400, 100,
            text="Выберите тему вопросов",
            font=("Arial", 28, "bold"),
            fill="gold",
            anchor="center"
        )

        themes = [
            ("Общие знания", "questions/general.json"),
            ("География", "questions/geography.json"),
            ("Наука", "questions/science.json"),
            ("Кино", "questions/cinema.json")
        ]

        y_start = 200
        for i, (name, path) in enumerate(themes):
            self.create_clickable_text_button(
                400, y_start + i * 60, name,
                bg="#2c4a70", fg="white", font=("Arial", 14), width_px=250,
                command=lambda p=path: self.start_game_with_theme(p)
            )

        # Кнопка "Назад"
        self.create_clickable_text_button(
            400, y_start + len(themes) * 60 + 30, "Назад",
            bg="#d9534f", fg="white", font=("Arial", 12), width_px=120,
            command=self.show_main_menu
        )

    def start_game_with_theme(self, theme_path):
        """Запускает игру с выбранным набором вопросов."""
        try:
            self.questions = load_questions(theme_path)
            if len(self.questions) < 15:
                messagebox.showwarning("Ошибка", f"В теме недостаточно вопросов! Нужно 15, есть {len(self.questions)}.")
                return
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить вопросы:\n{e}")
            return

        self.current_question_index = 0
        self.used_hints = set()
        self.guaranteed_prize = 0
        # Очистка подсказок
        for attr in ['hint_call_message', 'hint_audience_histogram', 'hint_50_hidden']:
            if hasattr(self, attr):
                delattr(self, attr)
        self.PRIZE_TIERS = [
            100, 200, 300, 500, 1000,
            2000, 4000, 8000, 16000, 32000,
            64000, 125000, 250000, 500000, 1000000
        ]
        self.SAFE_LEVELS = {5: 1000, 10: 32000}

        self.show_game_screen()


    def show_game_screen(self):
        self.canvas.delete("all")

        game_bg = self.load_background("game_background.jpg") or self.load_background("background.jpg")
        if game_bg:
            self.canvas.create_image(0, 0, anchor="nw", image=game_bg)
            self.game_bg_image = game_bg
        else:
            self.canvas.create_rectangle(0, 0, 800, 600, fill="#0a0f25", outline="")

        current_q = self.questions[self.current_question_index]

        # Вопрос
        self.canvas.create_text(
            400, 80,
            text=current_q.question,
            font=("Arial", 18, "bold"),
            fill="white",
            width=600,
            justify="center",
            anchor="center"
        )

        # Кнопки ответов (с учётом 50/50)
        options = ["A", "B", "C", "D"]
        y_pos = 480
        for i, (opt, text) in enumerate(zip(options, current_q.options)):
            x_pos = 150 + i * 130
            full_text = f"{opt}: {text}"

            # Скрытие при 50/50
            if hasattr(self, 'hint_50_hidden') and i in self.hint_50_hidden:
                continue

            self.create_clickable_text_button(
                x_pos, y_pos, full_text,
                bg="#2c4a70", fg="white", font=("Arial", 11), width_px=140,
                command=lambda idx=i: self.on_answer_selected(idx)
            )

        # Отображение подсказок
        y_hint = 200
        if hasattr(self, 'hint_call_message'):
            self.canvas.create_text(
                400, y_hint,
                text=self.hint_call_message,
                font=("Arial", 12, "italic"),
                fill="lightblue",
                width=600,
                justify="center",
                anchor="center"
            )
            y_hint += 40

        if hasattr(self, 'hint_audience_histogram'):
            self.canvas.create_text(
                150, y_hint,  # ← левее
                text=self.hint_audience_histogram,
                font=("Courier", 10),
                fill="lightgreen",
                width=500,
                justify="left",  # ← выравнивание по левому краю
                anchor="nw"      # ← привязка к левому верхнему углу
            )
            y_hint += 100

        self.draw_prize_scale()
        self.draw_hint_buttons()

    def draw_prize_scale(self):
        x = 700
        y_start = 100
        step = 30
        for i, prize in enumerate(reversed(self.PRIZE_TIERS)):
            level = 14 - i
            is_current = (level == self.current_question_index)
            is_safe = (level + 1 in self.SAFE_LEVELS) and (level >= self.current_question_index)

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
        hints = [
            ("50/50", self.use_hint_50, "50"),
            ("Звонок другу", self.use_hint_call, "call"),
            ("Помощь зала", self.use_hint_audience, "audience")
        ]
        y_start = 150
        for i, (text, cmd, key) in enumerate(hints):
            if key not in self.used_hints:
                self.create_clickable_text_button(
                    80, y_start + i * 40, text,
                    bg="#5a3a0a", fg="gold", font=("Arial", 10), width_px=120,
                    command=cmd
                )

    # === ПОДСКАЗКИ ===
    def use_hint_50(self):
        if "50" in self.used_hints:
            return
        current_q = self.questions[self.current_question_index]
        correct_idx = current_q.correct
        wrong_indices = [i for i in range(4) if i != correct_idx]
        kept_wrong = random.choice(wrong_indices)
        self.hint_50_hidden = [i for i in range(4) if i not in (correct_idx, kept_wrong)]
        self.used_hints.add("50")
        self.show_game_screen()

    def use_hint_call(self):
        if "call" in self.used_hints:
            return
        current_q = self.questions[self.current_question_index]
        options = ["A", "B", "C", "D"]
        correct_opt = options[current_q.correct]
        if random.random() < 0.8:
            advice = f"Друг считает, что правильный ответ: {correct_opt}"
        else:
            wrong_opts = [opt for i, opt in enumerate(options) if i != current_q.correct]
            advice = f"Друг думает, что это: {random.choice(wrong_opts)}"
        self.hint_call_message = advice
        self.used_hints.add("call")
        self.show_game_screen()


    def use_hint_audience(self):
        if "audience" in self.used_hints:
            return
        current_q = self.questions[self.current_question_index]
        correct_idx = current_q.correct

        # Генерируем вес для правильного ответа (50–70%)
        correct_weight = random.randint(50, 70)
        remaining = 100 - correct_weight

        # Распределяем остаток между 3 неправильными
        wrong_weights = [0, 0, 0]
        for i in range(remaining):
            # Выбираем случайный индекс среди трёх
            idx = random.randint(0, 2)
            wrong_weights[idx] += 1

        # Собираем полный список весов
        weights = []
        wrong_iter = iter(wrong_weights)
        for i in range(4):
            if i == correct_idx:
                weights.append(correct_weight)
            else:
                weights.append(next(wrong_iter))

        # Формируем гистограмму
        histogram = []
        options = ["A", "B", "C", "D"]
        for i, (opt, weight) in enumerate(zip(options, weights)):
            bars = "█" * max(1, weight // 5)  # минимум 1 блок
            line = f"{opt}: {bars} ({weight}%)"
            histogram.append(line)

        self.hint_audience_histogram = "\n".join(histogram)
        self.used_hints.add("audience")
        self.show_game_screen()

    # === ОБРАБОТКА ОТВЕТОВ ===
    def on_answer_selected(self, answer_index):
        current_q = self.questions[self.current_question_index]
        is_correct = (answer_index == current_q.correct)

        if self.current_question_index + 1 in self.SAFE_LEVELS:
            self.guaranteed_prize = self.SAFE_LEVELS[self.current_question_index + 1]

        self.answer_result = {
            'is_correct': is_correct,
            'selected_index': answer_index,
            'explanation': current_q.explanation or "Пояснение недоступно."
        }

        self.show_answer_result()


    def show_answer_result(self):
        self.canvas.delete("all")

        game_bg = self.load_background("game_background.jpg") or self.load_background("background.jpg")
        if game_bg:
            self.canvas.create_image(0, 0, anchor="nw", image=game_bg)
            self.game_bg_image = game_bg
        else:
            self.canvas.create_rectangle(0, 0, 800, 600, fill="#0a0f25", outline="")

        current_q = self.questions[self.current_question_index]
        result = self.answer_result
        is_correct = result['is_correct']
        selected_idx = result['selected_index']

        # Вопрос
        self.canvas.create_text(
            400, 80,
            text=current_q.question,
            font=("Arial", 18, "bold"),
            fill="white",
            width=600,
            justify="center",
            anchor="center"
        )

        # Кнопки ответов
        options = ["A", "B", "C", "D"]
        y_pos = 480
        for i, (opt, text) in enumerate(zip(options, current_q.options)):
            x_pos = 150 + i * 130
            full_text = f"{opt}: {text}"
            if i == selected_idx:
                bg_color = "#2ecc71" if is_correct else "#e74c3c"
            elif i == current_q.correct and not is_correct:
                bg_color = "#2ecc71"
            else:
                bg_color = "#2c4a70"

            self.create_clickable_text_button(
                x_pos, y_pos, full_text,
                bg=bg_color, fg="white", font=("Arial", 11), width_px=140,
                command=None
            )

        # Пояснение
        exp = result.get('explanation', '').strip() or "🔍 Пояснение отсутствует."
        self.canvas.create_text(
            400, 320,
            text=exp,
            font=("Arial", 12),
            fill="gold",
            width=600,
            justify="center",
            anchor="center"
        )

        # Определяем итоговую сумму
        if is_correct:
            if self.current_question_index == 14:
                final_prize = 1000000
                correct_count = 15
            else:
                # Игрок ещё не завершил игру — просто переход
                self.create_clickable_text_button(
                    400, 400, "Перейти к следующему вопросу",
                    bg="#2ecc71", fg="white", font=("Arial", 14, "bold"), width_px=300,
                    command=self.next_question
                )
                self.draw_prize_scale()
                return
        else:
            # Проигрыш
            final_prize = self.guaranteed_prize
            correct_count = self.current_question_index  # до текущего (он неверный)

        # Показываем финальный экран
        self.show_final_results(correct_count, final_prize)

    def next_question(self):
        # Очистка подсказок перед следующим вопросом
        for attr in ['hint_call_message', 'hint_audience_histogram', 'hint_50_hidden']:
            if hasattr(self, attr):
                delattr(self, attr)
        self.current_question_index += 1
        self.show_game_screen()

    def confirm_exit(self):
        answer = messagebox.askyesno("Выход", "Вы действительно хотите выйти?")
        if answer:
            self.root.destroy()

    def show_final_results(self, correct_count, final_prize):
        self.canvas.delete("all")

        game_bg = self.load_background("game_background.jpg") or self.load_background("background.jpg")
        if game_bg:
            self.canvas.create_image(0, 0, anchor="nw", image=game_bg)
            self.game_bg_image = game_bg
        else:
            self.canvas.create_rectangle(0, 0, 800, 600, fill="#0a0f25", outline="")

        # Заголовок
        self.canvas.create_text(
            400, 120,
            text="Игра завершена!",
            font=("Arial", 32, "bold"),
            fill="gold",
            anchor="center"
        )

        # Итоги
        summary = f"Правильных ответов: {correct_count} из 15\n\nИтоговый выигрыш: {final_prize:,} ₽"
        self.canvas.create_text(
            400, 250,
            text=summary,
            font=("Arial", 16),
            fill="white",
            justify="center",
            anchor="center"
        )

        # Кнопка возврата
        self.create_clickable_text_button(
            400, 350,
            "В главное меню",
            bg="#ffcc00",
            fg="black",
            font=("Arial", 16, "bold"),
            width_px=220,
            command=self.show_main_menu
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = MillionaireApp(root)
    root.mainloop()