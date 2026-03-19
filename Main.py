import openai
from tkinter import *
from tkinter import ttk
from ttkthemes import ThemedTk
client = openai.OpenAI(api_key = "")
from ttkthemes import ThemedTk
window = ThemedTk(theme="black")
window.configure(themebg="black")
window.geometry("900x800")
window.title("PolyGenix")
window.resizable(False, False)
score = 0
questions = 1
def check(uanswer):
    global questions
    global score
    if answer==uanswer:
        score += 1
        lblscore.configure(text="score: " + str(score) + "/" +str(questions))
        pb['value'] +=20
    else:
        lblscore.configure(text="score: " + str(score) + "/" +str(questions))

    generate_question()
    questions += 1


question_label = ttk.Label(window, text="", font= 20)
question_label.pack(pady = 50)

framebuttons= ttk.Frame()
framebuttons.pack()

yesbtn= ttk.Button(framebuttons, text="Yes", command=lambda:check("yes"))
yesbtn.pack(side='left')
nobtn= ttk.Button(framebuttons, text="No", command=lambda:check("no"))
nobtn.pack(side='right')

lblscore=ttk.Label(window, text="score",font = 30)
lblscore.pack(pady= 20,)

pb = ttk.Progressbar(window, length= 400)
pb.pack()

def generate_question():
    global answer
    response = client.chat.completions.create(
        model='gpt-3.5-turbo',
        messages=[
            {"role": "system", "content": "Generate a simple yes/no question in english about computer technology with a clear correct answer."
                "Return the format: 'Question: <question> | Answer <yes/no>' "},
            {"role": "user", "content": "Generate a simple yes/no question"}
        ]
    )
    #print(response)
    result = response.choices[0].message.content.strip()
    print(result)
    question_part, answer_part = result.split(" | ")
    print(question_part)
    print(answer_part)
    question = question_part.strip().replace("Answer: ", "").strip().lower()
    answer = answer_part.strip().replace("Answer: ", "").strip().lower()
    print(question)
    print(answer)
    question_label.configure(text=question)




generate_question()
window.mainloop()