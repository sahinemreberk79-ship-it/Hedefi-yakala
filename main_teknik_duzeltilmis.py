import turtle
import threading
import time
import random
from tkinter import messagebox
t = turtle.Turtle()
e = turtle.Turtle()
p = turtle.Screen()
sayac = 0
e.speed(1)
puan = 0
p.title(f"puanın {puan} ve {sayac} saniye oynadın")
t.speed(0)
p.bgcolor("gray")
p.listen()
e.color("orange")
e.shape("circle")
e.shapesize(3,3,3)
def koruma():
    if t.distance(e) < 35:
        global puan
        global sayac
        tomato = random.randint(-300,300)
        potato = random.randint(-300,300)
        e.penup()
        e.speed(0)
        e.goto(tomato,potato)
        e.speed(1)
        e.pendown()
        puan += 1
        p.title(f"puan:{puan} ve {sayac} saniye oynadın")
        print("dokundun!")
        p.bgcolor("yellow")
        return tomato,potato
    else:
        p.bgcolor("gray")
def zaman():
    global sayac
    sayac += 1
    p.ontimer(zaman,1000)
zaman()
def w():
    t.setheading(90)
    t.forward(50)
    koruma()
def a():
    t.setheading(180)
    t.forward(50)
    koruma()
def s():
    t.setheading(270)
    t.forward(50)
    koruma()
def d():
    t.setheading(0)
    t.forward(50)
    koruma()
def spawn():
    x = random.randint(-300,300)
    y = random.randint(-300,300)
    e.penup()
    e.speed(0)
    e.goto(x,y)
    e.speed(1)
    e.pendown()
    print("puan geri geldi")
son = (p.textinput("SORU","oyun iyimi:evet/hayır") or "").lower()
if son == "evet":
    messagebox.showinfo("ADAMSİN","EVET ADAMIMMMMM")
else:
    messagebox.showerror("You need permission to perform this action","10 SANİYE İÇİNDE SİLİYORUM SYSTEM_32 Yİ")
    time.sleep(10)
    messagebox.showinfo("inandinmi la PUHAHAHAGAHAA","tatli bir saka😭.neyse simdi oyuna bak ve oyna")
t.write("WASD İLE HAREKET SPACE\n ÇİZGİLERİ SİL R\n PUANI GERİ GETİR", align="center", font=("italic", 20, "bold"))
p.onkey(w,"w")
p.onkey(a,"a")
p.onkey(s,"s")
p.onkey(d,"d")
p.onkey(spawn,"r")
p.onkey(lambda:(t.clear(),e.clear()),"space")
while True:
    ran = random.choice([0,90,180,270,360])
    e.setheading(ran)
    e.forward(50)
print("merhaba oyuna hos gelidiniz wasd ile oynarsiniz space cizgileri siler r yeniden getirir puanı")
p.mainloop()