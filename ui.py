THEME_COLOR = "#375362"
from tkinter import *
from quiz_brain import QuizBrain
class UserInterface:
    def __init__(self,quiz_brain: QuizBrain ):
        self.quiz= quiz_brain
        self.window = Tk()
        self.window.title("Quizlet")
        self.window.config(bg=THEME_COLOR,padx=20,pady=20)

        self.score_label = Label(text=f"Score : 0", fg='white', bg=THEME_COLOR)
        self.score_label.grid(row=0, column=1)


        self.canvas = Canvas(width=300,height=250,bg='white')
        self.question_text = self.canvas.create_text(
            150,
            125,
            width=280,
            text=f"Question text",
            fill=THEME_COLOR,
            font=("Arial",20,'italic')
        )
        self.canvas.grid(row=1,column=0,columnspan=2, pady=50)

        true_img = PhotoImage(file="images/true.png")
        self.true_button = Button(image=true_img,highlightthickness=0,command=self.check_answer_right)
        self.true_button.grid(row=2,column=0)

        false_img = PhotoImage(file="images/false.png")
        self.false_button = Button(image=false_img,highlightthickness=0,command=self.check_answer_wrong)
        self.false_button.grid(row=2,column=1)

        self.get_next_question()

        self.window.mainloop()

    def get_next_question(self):
        if self.quiz.still_has_questions():
            self.canvas.config(bg="white")
            self.score_label.config(text=f"Score: {self.quiz.score}")
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text, text=q_text)
        else:
            self.canvas.itemconfig(self.question_text,text="You have finished the quiz")
            self.true_button.config(state="disabled")
            self.false_button.config(state="disabled")


    def check_answer_right(self):
        is_right = self.quiz.check_answer("True")
        self.give_feedback(is_right)
    def check_answer_wrong(self):
        is_right = self.quiz.check_answer("False")
        self.give_feedback(is_right)
    def give_feedback(self,is_right):
        if is_right:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg='red')
        self.window.after(1000,self.get_next_question)
