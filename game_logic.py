# game_logic.py
import json
import os
import random
from typing import List, Dict, Optional


# game_logic.py (обновлённая часть)

class Question:
    def __init__(self, question: str, options: List[str], correct: int, difficulty: int, explanation: str = ""):
        self.question = question
        self.options = options
        self.correct = correct
        self.difficulty = difficulty
        self.explanation = explanation  # ← новое поле

    def is_correct(self, answer_index: int) -> bool:
        return answer_index == self.correct

    def get_correct_answer_text(self) -> str:
        return self.options[self.correct]

    def __repr__(self):
        return f"Question('{self.question}', difficulty={self.difficulty})"


def load_questions(filename: str = "questions.json") -> List[Question]:
    """Загружает вопросы из JSON-файла."""
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Файл {filename} не найден. Поместите его в корень проекта.")

    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)

    questions = []
    for item in data:
        explanation = item.get("explanation", "")
        q = Question(
            question=item["question"],
            options=item["options"],
            correct=item["correct"],
            difficulty=item["difficulty"],
            explanation=explanation
        )
        questions.append(q)

    return questions

if __name__ == "__main__":
    qs = load_questions()
    print(f"Загружено {len(qs)} вопросов")
    for q in qs[:3]:
        print(q)
        print("Правильный ответ:", q.options[q.correct])
