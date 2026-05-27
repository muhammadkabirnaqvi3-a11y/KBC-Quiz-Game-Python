import time
import random
from tkinter import *
from PIL import Image, ImageTk
root = Tk()
width = 1920
height = 900

root.title("Kaun Baneyga Crorepati")
root.geometry(f"{width}x{height}")
canvas = Canvas(root, width = 1920 , height = 900, bg="black", highlightthickness=0)

# logo = Image.open("20.png")
# logo_ = ImageTk.PhotoImage(logo)
# logo_label = Label(root, image=logo_, bg = "black")
# logo_label.place(x = (width/2)-580, y = (height/2)-365)    # 380*80

def lifeline_used():
    global lifeline
    correct = answers[i+1]
    options = {"A": (b1, t1), "B": (b2, t2), "C": (b3, t3), "D": (b4, t4)}

    wrong_choices = [key for key in options.keys() if key != correct]

    to_highlight = random.sample(wrong_choices, 2)

    for choice in to_highlight:
        button, text = options[choice]
        canvas.itemconfig(button, fill="yellow")
        canvas.itemconfig(text, fill="darkblue")

    lifeline.destroy()
    lifeline = Button(root, text="❌", bg="red", fg="white", font="Arial 16 bold")
    lifeline.place(x=265, y=40)
lifeline = Button(root, text= "50:50", bg = "blue", fg = "white", font = "Arial 16 bold", command= lifeline_used)
lifeline.place(x = 265, y = 40 )

def lifelineaudience_used():
    global lifelineaudience, time_left
    time_left = 0
    time_left += 150
    lifelineaudience.destroy()
    lifelineaudience = Button(root, text= "❌", bg = "red", fg = "white", font = "Arial 16 bold")
    lifelineaudience.place(x = 480, y = 35 )
lifelineaudience = Button(root, text= " 👥 ", bg = "blue", fg = "white", font = "Arial 16 bold", command = lifelineaudience_used)
lifelineaudience.place(x = 480, y = 35 )

def lifelinecall_used():
    global time_left, lifelinecall
    time_left = 0
    time_left += 240
    lifelinecall.destroy()
    lifelinecall = Button(root, text= "❌", bg = "red", fg = "white", font = "Arial 16 bold")
    lifelinecall.place(x = 690, y = 40 )
lifelinecall = Button(root, text= " 📞 ", bg = "blue", fg = "white", font = "Arial 16 bold",command = lifelinecall_used)
lifelinecall.place(x = 690, y = 40 )

canvas.create_oval(455,410,545,490,fill= "black",outline="gold", width= 4)
canvas.create_oval(20,450,990,550, fill= "black",outline="gold", width= 4)
canvas.pack()

canvas.create_line(0,500,20,500, fill="gold", width = 4)
canvas.create_line(990, 500, 1010, 500, fill= "gold", width = 4)
canvas.create_line(0,630,90,630, fill = "gold", width=3)
canvas.create_line(460,630,550,630, fill = "gold", width=3)
canvas.create_line(920,630,1010,630, fill = "gold", width=3)
canvas.create_line(0,720,90,720, fill = "gold", width=3)
canvas.create_line(460,720,550,720, fill = "gold", width=3)
canvas.create_line(920,720,1010,720, fill = "gold", width=3)

questions = ["Which of these professions primarily involves posting on social media?","Which of these are acrylic and oil types of?",
             "What is the capital of France?","Which planet is known as the Red Planet?","What color do you get when you mix red and white?",
             "What is the largest mammal on Earth?","Which organ in the human body is primarily responsible for detoxification?",
             "Which continent has the most countries?","What is the powerhouse of the cell?","Which language has the most native speakers in the world?",
             "Which animal is known as man's best friend?","Which country hosted the 2024 Summer Olympics?","What is the chemical symbol for Gold?",
             "Who painted the Mona Lisa?","Who painted the ceiling of the Sistine Chapel?"]

answers = ["A","A","B","C","C","B","A","B","B","B","B","A","B","B","A","P"]

q1 = canvas.create_text(500,500, text= questions[0], font = "Arial 19 bold", fill = "white", width = 850,  anchor = "center")

b1 = canvas.create_oval(90, 590, 460, 670, outline="gold",fill = "black", width = 3)   # w = 370 and h  = 80 
b2 = canvas.create_oval(550, 590, 920, 670, outline="gold",fill = "black", width = 3) 
b3 = canvas.create_oval(90, 680, 460, 760, outline="gold",fill = "black", width = 3) 
b4 = canvas.create_oval(550, 680, 920, 760, outline="gold",fill ="black", width = 3)
    
b1_list=["A. Influencer", "A. Sauces", "A. Madrid", "A. Earth", "A. Purple", "A. Blue Whale", "A. Kidney", "A. Europe", "A. Ribosome", "A. English", "A. Dog", "A. Japan", "A. Go", "A. Leonardo da Vinci", "A. Raphael"]
b2_list=["B. Gardener", "B. Paints", "B. Rome", "B. Venus", "B. Pink", "B. Elephant", "B. Liver", "B. Africa", "B. Mitochondria", "B. Mandarin Chinese", "B. Cat", "B. France", "B. Au", "B. Vincent van Gogh","B. Michelangelo"]  
b3_list=["C. Lawyer", "C. Clothes", "C. Paris", "C. Mars", "C. Orange", "C. Giraffe", "C. Heart", "C. South America", "C. Nucleus", "C. Spanish", "C. Rabbit", "C. USA", "C. Ag", "C. Pablo Picasso", "C. Donatello"]
b4_list=["D. Driver", "D. Phones", "D. Berlin", "D. Jupiter", "D. Green", "D. Hippopotamus", "D. Lungs", "D. Asia", "D. Chloroplast", "D. Arabic", "D. Parrot", "D. Australia", "D. Gd", "D. Claude Monet", "D. Caravaggio"] 

t1 = canvas.create_text(275, 630, text= b1_list[0], fill="white", font="Arial 19 bold" )
t2 = canvas.create_text(735, 630, text= b2_list[0], fill="white", font="Arial 19 bold" )
t3 = canvas.create_text(275, 720, text= b3_list[0], fill="white", font="Arial 19 bold" )
t4 = canvas.create_text(735, 720, text= b4_list[0], fill="white", font="Arial 19 bold" )

def new():
    global i
    if i >= len(questions):
        can()
    if i < 14:
        canvas.itemconfig(t1, text= b1_list[i], fill="white")
    canvas.itemconfig(b1, fill="black")
    canvas.itemconfig(t2, text= b2_list[i], fill="white")
    canvas.itemconfig(b2, fill="black")
    canvas.itemconfig(t3, text= b3_list[i], fill="white")
    canvas.itemconfig(b3, fill="black")
    canvas.itemconfig(t4, text= b4_list[i], fill="white")
    canvas.itemconfig(b4, fill="black")
    canvas.itemconfig(q1, text=questions[i])
    update_price_box(i)
    timer()

i = 0 
def clickformcqs1(event=None):
    canvas.itemconfig(b1, fill="yellow")
    canvas.itemconfig(t1, fill="darkblue")
    global i
    i += 1
    canvas.after(1500, lambda: for_answer("A", b1, t1))
    canvas.after(2500, new)
      
def clickformcqs2(event=None):
    canvas.itemconfig(b2, fill="yellow")
    canvas.itemconfig(t2, fill="darkblue")
    global i
    i += 1
    canvas.after(1500, lambda: for_answer("B", b2, t2))
    canvas.after(2500, new)

def clickformcqs3(event=None):
    canvas.itemconfig(b3, fill="yellow")
    canvas.itemconfig(t3, fill="darkblue")
    global i
    i += 1
    canvas.after(1500, lambda: for_answer("C", b3, t3))
    canvas.after(2500, new)
            
def clickformcqs4(event=None):
    canvas.itemconfig(b4, fill="yellow")
    canvas.itemconfig(t4, fill="darkblue")
    global i
    i += 1
    canvas.after(1500, lambda: for_answer("D", b4, t4))
    canvas.after(2500, new)
        
canvas.tag_bind(b1,"<Button-1>", clickformcqs1) 
canvas.tag_bind(t1,"<Button-1>", clickformcqs1) 
canvas.tag_bind(b2,"<Button-1>", clickformcqs2) 
canvas.tag_bind(t2,"<Button-1>", clickformcqs2) 
canvas.tag_bind(b3,"<Button-1>", clickformcqs3) 
canvas.tag_bind(t3,"<Button-1>", clickformcqs3) 
canvas.tag_bind(b4,"<Button-1>", clickformcqs4) 
canvas.tag_bind(t4,"<Button-1>", clickformcqs4) 

canvas.create_rectangle(1100, 20, 1470, 780, fill= "black", outline= "blue", width = 2)  

prizes = ["Rs 5,000","Rs 10,000","Rs 20,000","Rs 40,000","Rs 80,000","Rs 1,60,000","Rs 3,20,000","Rs 6,40,000",
          "Rs 12,50,000","Rs 25,00,000","Rs 50,00,000","Rs 1 CRORE","Rs 3 CRORE","Rs 5 CRORE","Rs 7 CRORE" ]
for j, prize in enumerate(prizes, 0):
    level = j + 1
    gap = 50
    text = f"{prize}"
    text_table = canvas.create_text(1150, 750-j*gap, text = text, fill = "orange", font = "Arial 20 bold", anchor = "w")
for j in range(15):
    level = j + 1
    text = f"{level}"
    text_table = canvas.create_text(1400, 750-j*gap, text = text, fill = "orange", font = "Arial 20 bold", anchor = "w")

def can():
    canvas.delete("all")
    canvas.create_rectangle(0,0,1920,900,fill="black") 
    canvas.create_text(500,500, text = f"Congratulations! You have got {prizes[i-2]}" ,fill="white", font="Arial 23 bold", anchor="center")

timer_text = canvas.create_text(500, 430, text="60", fill="white", font="Arial 17 bold")
time_left = 60
timer_id = None
def timer():
    global time_left, timer_id
    time_left = 60
    if timer_id:
        root.after_cancel(timer_id)
    update_timer()
def update_timer():
    global time_left, timer_id
    if time_left >= 0:
        canvas.itemconfig(timer_text, text=str(time_left))
        time_left -= 1
        timer_id = root.after(1000, update_timer)
    else:
        canvas.itemconfig(timer_text, text="0")
        canvas.after(1000,can)
timer()

def for_answer(choice, button, text):
    if choice == answers[i]:
        canvas.itemconfig(button, fill="green")
        canvas.itemconfig(text, fill="white")
    else:
        canvas.itemconfig(button, fill="red")
        canvas.itemconfig(text, fill="white")  
        canvas.after(1000,can)
        
current_rectangle = None
def update_price_box(i):
    print(i)
    global current_rectangle 
    if current_rectangle is not None:
        canvas.delete(current_rectangle)
        print("wow")
    current_rectangle = canvas.create_rectangle(1120, 770 - (50 * (i - 1)), 1450, 730 - (50 * (i - 1)), outline="yellow", width=5)        
    print("yes")    

        









root.mainloop()