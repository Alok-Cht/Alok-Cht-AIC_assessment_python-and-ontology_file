
import tkinter as tk
from tkinter import ttk, messagebox
import random
import math

USERS = ["Student_Alex", "Student_Bob"]

# 20 questions each
WORK_QUESTIONS = [
    {"text": "Work: A force of 12 N moves an object 5 m. Calculate work done (J).", "answer": 60.0},
    {"text": "Work: A force of 20 N moves a box 3 m. Find the work done (J).", "answer": 60.0},
    {"text": "Work: A force of 8 N moves a cart 7 m. Calculate work (J).", "answer": 56.0},
    {"text": "Work: A force of 15 N moves an object 4 m. Work done (J)?", "answer": 60.0},
    {"text": "Work: A force of 50 N pushes a crate 6 m. Find work (J).", "answer": 300.0},
    {"text": "Work: A force of 30 N moves a sled 10 m. Calculate work (J).", "answer": 300.0},
    {"text": "Work: A force of 25 N moves a trolley 2 m. Work done (J)?", "answer": 50.0},
    {"text": "Work: A force of 18 N moves a chair 9 m. Find work (J).", "answer": 162.0},
    {"text": "Work: A force of 40 N moves an object 1.5 m. Work done (J)?", "answer": 60.0},
    {"text": "Work: A force of 6 N moves a toy 12 m. Calculate work (J).", "answer": 72.0},
    {"text": "Work: Lift a 10 kg object by 2 m (g=9.8). Work done (J)?", "answer": 196.0},
    {"text": "Work: Lift a 5 kg object by 3 m (g=9.8). Work done (J)?", "answer": 147.0},
    {"text": "Work: Lift a 20 kg object by 1.5 m (g=9.8). Work done (J)?", "answer": 294.0},
    {"text": "Work: Lift a 12 kg bag by 4 m (g=9.8). Work done (J)?", "answer": 470.4},
    {"text": "Work: Lift a 8 kg object by 2.5 m (g=9.8). Work done (J)?", "answer": 196.0},
    {"text": "Work: Lift a 50 kg person up 0.8 m (g=9.8). Work done (J)?", "answer": 392.0},
    {"text": "Work: Lift a 2.5 kg book by 1.2 m (g=9.8). Work done (J)?", "answer": 29.4},
    {"text": "Work: Lift a 30 kg box by 2 m (g=9.8). Work done (J)?", "answer": 588.0},
    {"text": "Work: Lift a 16 kg bucket by 0.75 m (g=9.8). Work done (J)?", "answer": 117.6},
    {"text": "Work: Lift a 7 kg object by 6 m (g=9.8). Work done (J)?", "answer": 411.6},
]

POWER_QUESTIONS = [
    {"text": "Power: If work done is 100 J in 10 s, calculate power (W).", "answer": 10.0},
    {"text": "Power: A machine does 200 J of work in 20 s. Find power (W).", "answer": 10.0},
    {"text": "Power: 50 J of work is done in 5 s. Calculate power (W).", "answer": 10.0},
    {"text": "Power: 300 J of work is done in 15 s. Find power (W).", "answer": 20.0},
    {"text": "Power: 600 J of work is done in 30 s. Calculate power (W).", "answer": 20.0},
    {"text": "Power: 400 J of work is done in 20 s. Find power (W).", "answer": 20.0},
    {"text": "Power: 150 J of work is done in 15 s. Find power (W).", "answer": 10.0},
    {"text": "Power: 240 J of work is done in 12 s. Calculate power (W).", "answer": 20.0},
    {"text": "Power: 90 J of work is done in 9 s. Find power (W).", "answer": 10.0},
    {"text": "Power: 500 J of work is done in 25 s. Calculate power (W).", "answer": 20.0},
    {"text": "Power: 360 J of work is done in 18 s. Find power (W).", "answer": 20.0},
    {"text": "Power: 220 J of work is done in 11 s. Calculate power (W).", "answer": 20.0},
    {"text": "Power: 75 J of work is done in 15 s. Find power (W).", "answer": 5.0},
    {"text": "Power: 180 J of work is done in 12 s. Calculate power (W).", "answer": 15.0},
    {"text": "Power: 270 J of work is done in 9 s. Find power (W).", "answer": 30.0},
    {"text": "Power: 64 J of work is done in 8 s. Calculate power (W).", "answer": 8.0},
    {"text": "Power: 96 J of work is done in 6 s. Find power (W).", "answer": 16.0},
    {"text": "Power: 144 J of work is done in 18 s. Calculate power (W).", "answer": 8.0},
    {"text": "Power: 1000 J of work is done in 40 s. Find power (W).", "answer": 25.0},
    {"text": "Power: 525 J of work is done in 21 s. Calculate power (W).", "answer": 25.0},
]

HINTS = {
    "Work": {
        "low": "Hint: Use W = F × d (or W = m×g×h for lifting). Your answer is LOWER—check multiplication.",
        "high": "Hint: Use W = F × d (or W = m×g×h for lifting). Your answer is HIGHER—re-check numbers/units."
    },
    "Power": {
        "low": "Hint: Use P = W ÷ t. Your answer is LOWER—check division.",
        "high": "Hint: Use P = W ÷ t. Your answer is HIGHER—check division."
    }
}

def parse_number(s: str):
    try:
        return float(s)
    except ValueError:
        return None

def is_correct(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-6)


class EnergyITS(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Energy Intelligent Tutoring System")
        self.geometry("900x520")
        self.student = None
        self.show_login()

    # ---------- LOGIN PAGE ----------
    def show_login(self):
        self.clear()

        frame = ttk.Frame(self, padding=30)
        frame.pack(expand=True)

        ttk.Label(frame, text="Energy Intelligence System Login", font=("Segoe UI", 20, "bold")).pack(pady=20)

        ttk.Label(frame, text="Username").pack(pady=5)
        self.username = tk.StringVar()  # empty
        entry = ttk.Entry(frame, textvariable=self.username, width=30, justify="center")
        entry.pack(pady=5)
        entry.focus_set()

        ttk.Button(frame, text="Login", command=self.login).pack(pady=20)

    def login(self):
        user = self.username.get().strip()
        if user not in USERS:
            messagebox.showerror(
                "Login Failed",
                "Invalid username.\nValid users:\n• Student_Alex\n• Student_Bob"
            )
            return
        self.student = user
        self.show_quiz()

    # ---------- QUIZ PAGE ----------
    def show_quiz(self):
        self.clear()

        self.score = 0
        self.total = 0

        self.concept = tk.StringVar(value="Work")
        self.question = tk.StringVar()
        self.status = tk.StringVar(value="Type an answer and press Submit.")
        self.score_text = tk.StringVar()

        frame = ttk.Frame(self, padding=20)
        frame.pack(fill="both", expand=True)
        frame.columnconfigure(0, weight=1)

        ttk.Label(frame, text=f"Welcome, {self.student}", font=("Segoe UI", 16, "bold")).grid(row=0, column=0, pady=(10, 4))
        ttk.Label(frame, textvariable=self.score_text).grid(row=1, column=0, pady=(0, 10))

        selector = ttk.Combobox(frame, values=["Power", "Work"], textvariable=self.concept,
                                state="readonly", width=12, justify="center")
        selector.grid(row=2, column=0, pady=10)
        selector.bind("<<ComboboxSelected>>", lambda e: self.load_question())

        ttk.Label(frame, textvariable=self.question, wraplength=760,
                  font=("Segoe UI", 12), justify="center").grid(row=3, column=0, pady=20)

        self.answer = ttk.Entry(frame, width=26, justify="center")
        self.answer.grid(row=4, column=0)
        self.answer.bind("<Return>", self.submit)

        # Buttons row (FIX: Reset is included and visible)
        btns = ttk.Frame(frame)
        btns.grid(row=5, column=0, pady=14)
        for i in range(3):
            btns.columnconfigure(i, weight=1)

        ttk.Button(btns, text="Submit", command=self.submit, width=12).grid(row=0, column=0, padx=8)
        ttk.Button(btns, text="Next Question", command=self.next_question, width=12).grid(row=0, column=1, padx=8)
        ttk.Button(btns, text="Reset", command=self.reset_quiz, width=12).grid(row=0, column=2, padx=8)

        ttk.Label(frame, textvariable=self.status).grid(row=6, column=0, pady=10)

        self.load_question()

    def bank(self):
        return POWER_QUESTIONS if self.concept.get() == "Power" else WORK_QUESTIONS

    def load_question(self):
        self.current = random.choice(self.bank())
        self.question.set(self.current["text"])
        self.answer.delete(0, tk.END)
        self.answer.focus_set()
        self.update_score()
        self.status.set("Type an answer and press Submit. Next works only if your typed answer is correct.")

    def submit(self, event=None):
        txt = self.answer.get().strip()
        if not txt:
            messagebox.showinfo("Answer required", "Please enter a numeric answer first.")
            return

        val = parse_number(txt)
        if val is None:
            messagebox.showerror("Invalid", "Please enter a numeric value only.")
            self.answer.focus_set()
            self.answer.selection_range(0, tk.END)
            return

        correct = float(self.current["answer"])
        self.total += 1

        if is_correct(val, correct):
            self.score += 1
            self.status.set("✅ Correct! Moving to next question.")
            self.update_score()
            self.after(250, self.load_question)
        else:
            hint = HINTS[self.concept.get()]["low" if val < correct else "high"]
            messagebox.showwarning("Hint", hint)
            self.status.set("❌ Wrong. Hint shown. Try again. (Next is blocked until correct.)")
            self.update_score()
            self.answer.focus_set()
            self.answer.selection_range(0, tk.END)

    def next_question(self):
        # Next works ONLY if typed answer is numeric AND correct.
        txt = self.answer.get().strip()
        if not txt:
            messagebox.showinfo("Blocked", "Next is blocked: please type your answer first.")
            self.answer.focus_set()
            return

        val = parse_number(txt)
        if val is None:
            messagebox.showerror("Blocked", "Next is blocked: please type a numeric value only.")
            self.answer.focus_set()
            self.answer.selection_range(0, tk.END)
            return

        correct = float(self.current["answer"])
        if not is_correct(val, correct):
            messagebox.showinfo("Blocked", "Next is blocked: your answer is not correct. Press Submit to get a hint.")
            self.answer.focus_set()
            self.answer.selection_range(0, tk.END)
            return

        # If correct, count it and move on
        self.total += 1
        self.score += 1
        self.update_score()
        self.load_question()

    def reset_quiz(self):
        # Reset score/attempts and load a new question (stay logged in)
        self.score = 0
        self.total = 0
        self.update_score()
        self.status.set("Quiz reset. Type an answer and press Submit.")
        self.load_question()

    def update_score(self):
        self.score_text.set(f"Score: {self.score} / {self.total}")

    def clear(self):
        for w in self.winfo_children():
            w.destroy()


if __name__ == "__main__":
    EnergyITS().mainloop()
