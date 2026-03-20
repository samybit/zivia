import tkinter as tk
from quiz_brain import QuizBrain
from pathlib import Path

# Color palettes
THEME_COLOR = "#1E1E2E"  # Deep navy/charcoal
CANVAS_COLOR = "#2A2B3C"  # Slightly lighter slate for the question card
QUESTION_COLOR = "#CDD6F4"  # Soft white for high readability
SCORE_COLOR = "#F38BA8"  # Pastel red/pink for a modern pop
RIGHT_ANSWER_COLOR = "#2E8B57"  # Soft green
WRONG_ANSWER_COLOR = "#B22222"  # Soft red


class QuizInterface:
    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain

        # Window setup
        self.window = tk.Tk()
        self.window.title("Zivia")
        self.window.config(bg=THEME_COLOR, padx=20, pady=20)

        # Window icon
        ICON_PATH = Path(__file__).parent / "images/logo.ico"
        try:
            self.window.iconbitmap(ICON_PATH)
        except tk.TclError:
            # .ico format isn't supported by iconbitmap on Linux/Mac
            pass

        # 1. MAKE WINDOW RESPONSIVE
        # Give weight to the grid so items stay centered when the window expands
        self.window.grid_columnconfigure(0, weight=1)
        self.window.grid_rowconfigure(1, weight=1)

        # Score label
        self.score_label = tk.Label(
            text="Score: 0", fg=SCORE_COLOR, bg=THEME_COLOR, font=("Arial", 20, "bold")
        )
        # Anchor to the East (right side) so it stays in the top corner
        self.score_label.grid(row=0, column=0, sticky="e")

        # Canvas to display the question
        self.canvas = tk.Canvas(
            width=330,
            height=250,
            bg="white",
            highlightthickness=4,
            highlightbackground=SCORE_COLOR,
        )
        self.question_text = self.canvas.create_text(
            165,  # horizontally (330 / 2)
            125,  # vertically (250 / 2)
            width=310,
            text="Question goes here",
            fill=QUESTION_COLOR,
            font=("Segoe UI", 20, "bold"),
        )
        # Centered automatically in a single column layout
        self.canvas.grid(row=1, column=0, pady=50)

        TRUE_IMAGE_PATH = Path(__file__).parent / "images/true.png"
        FALSE_IMAGE_PATH = Path(__file__).parent / "images/false.png"

        # 2. CREATE A FRAME FOR SYMMETRICAL BUTTONS
        self.buttons_frame = tk.Frame(self.window, bg=THEME_COLOR)
        self.buttons_frame.grid(row=2, column=0)

        # True Button (Note: The parent is now self.buttons_frame)
        self.true_image = tk.PhotoImage(file=TRUE_IMAGE_PATH)
        self.true_button = tk.Button(
            self.buttons_frame,
            image=self.true_image,
            highlightthickness=0,
            bd=0,
            relief="flat",
            bg=THEME_COLOR,
            activebackground=THEME_COLOR,
            command=self.true_pressed,
        )
        # pack() for simple left/right alignment
        self.true_button.pack(side="left", padx=35)

        # False Button (Note: The parent is now self.buttons_frame)
        self.false_image = tk.PhotoImage(file=FALSE_IMAGE_PATH)
        self.false_button = tk.Button(
            self.buttons_frame,
            image=self.false_image,
            highlightthickness=0,
            bd=0,
            relief="flat",
            bg=THEME_COLOR,
            activebackground=THEME_COLOR,
            command=self.false_pressed,
        )
        self.false_button.pack(side="right", padx=35)

        # KEYBOARD BINDINGS
        self.window.bind("<Left>", self.true_key_pressed)
        self.window.bind("<Right>", self.false_key_pressed)
        self.window.bind("t", self.true_key_pressed)
        self.window.bind("T", self.true_key_pressed)
        self.window.bind("f", self.false_key_pressed)
        self.window.bind("F", self.false_key_pressed)

        self.get_next_question()

    def get_next_question(self) -> None:
        self.canvas.config(bg=CANVAS_COLOR)

        if self.quiz.still_has_questions():
            self.score_label.config(text=f"Score: {self.quiz.score}|10")
            q_text = self.quiz.next_question()

            # Re-enable the buttons for the new question
            self.true_button.config(state="normal")
            self.false_button.config(state="normal")

            # Dynamically adjust font size based on question length
            if len(q_text) > 110:
                font_size = 16
            else:
                font_size = 18

            # Update both the text and the font in the same call
            self.canvas.itemconfig(
                self.question_text,
                text=q_text,
                font=("Segoe UI", font_size, "bold"),
                width=300,
            )

        else:
            # Display the final score directly on the canvas
            final_text = f"Quiz Ended.\n\nFinal Score: {self.quiz.score}/{self.quiz.question_number}"
            self.canvas.itemconfig(
                self.question_text,
                text=final_text,
                font=("Segoe UI", 24, "bold"),
            )
            self.true_button.config(state="disabled")
            self.false_button.config(state="disabled")

    def true_pressed(self) -> None:
        self.give_feedback(self.quiz.check_answer("True"))

    def false_pressed(self) -> None:
        self.give_feedback(self.quiz.check_answer("False"))

    def true_key_pressed(self, event) -> None:
        # Only accept the input if the button isn't disabled from a previous click
        if self.true_button.cget("state") == "normal":
            self.true_pressed()

    def false_key_pressed(self, event) -> None:
        if self.false_button.cget("state") == "normal":
            self.false_pressed()

    def give_feedback(self, is_right: bool) -> None:
        # Disable buttons to prevent double-clicking
        self.true_button.config(state="disabled")
        self.false_button.config(state="disabled")

        if is_right:
            self.canvas.config(bg=RIGHT_ANSWER_COLOR)
        else:
            self.canvas.config(bg=WRONG_ANSWER_COLOR)

        self.window.after(500, self.get_next_question)
