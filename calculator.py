from tkinter import *
import re

root = Tk()
root.geometry('300x350')
root.title('КАЛЬКУЛЯТОР ОТ ГЕО')
root.resizable(width=False,height=False)

vvod = Entry(font = 'Arial, 40',bg='black', fg='white',insertbackground='white',selectbackground="#D49800")
vvod.pack()

 
def  add(text):
    vvod.insert(END, text)
    
def create_num(text):
    return Button(root,
             bg = 'orange',
             padx= 20,pady=15,
             font='Arial,30',
             fg= 'white',
             text=f'   {text}   ',
             activebackground='green',
             command=lambda: add(text))
    

b1 = create_num('1')
b1.place(y=65)
b2 = create_num('2')
b2.place(y=125)
b3 = create_num('3')
b3.place(y=185)
b4 = create_num('4')
b4.place(x=85,y=65)
b5 = create_num('5')
b5.place(x=85,y=125)
b6 = create_num('6')
b6.place(x=85,y=185)
b7 = create_num('7')
b7.place(x=170,y=65)
b8 = create_num('8')
b8.place(x=170,y=125)
b9 = create_num('9')
b9.place(x=170,y=185)
b0 = create_num('0')
b0.place(x=85,y=245)


def result_func():
    try:
        str_res = vvod.get()
        if re.fullmatch(r'[0-9/*+-/.]+',str_res):
            vvod.delete(0,END)
            vvod.insert(0,f'{eval(str_res)}')
        else:
            vvod.delete(0,END)

    except ZeroDivisionError:
        vvod.insert(0,'На 0 нельзя')
    except NameError:
        vvod.delete(0,END)
    except SyntaxError:
        vvod.delete(0,END)
result = Button(root,
                bg = 'gray',
                padx= 12,pady=45,
                font='Arial,30',
                fg= 'white',
                text='=',
                activebackground='green',
                command=result_func)
result.place(x=255,y=245)


def del_text():
    vvod.delete(0,END)
    
delete = Button(root,
                bg = 'gray',
                padx= 4.5,pady=15,
                font='Arial,30',
                fg= 'white',
                text='Del',
                activebackground='green',
                command=del_text)
delete.place(x=255,y=65)


def del_charm():
    text = vvod.get()
    if text:
        vvod.delete(len(vvod.get())-1)
    
delete_1 = Button(root,
                bg = 'gray',
                padx= 12,pady=15,
                font='Arial,30',
                fg= 'white',
                text='<',
                activebackground='green',
                command=del_charm)
delete_1.place(x=255,y=125)


def create_znak(text,x,y,color):
 return Button(root,
                bg=color,
                padx=x,pady=y,
                font='Arial,30',
                fg='white',
                text=f'   {text}   ',
                activebackground='green',
                command=lambda: add(text))
 
plus = create_znak('+',20,15,'orange')
plus.place(y=245)

minus = create_znak('-',22,15,'orange')
minus.place(y=245,x=170)

proiz = create_znak('*',21.5,15,'orange')
proiz.place(y=305)

delenie = create_znak('/',22.5,15,'orange')
delenie.place(x=85,y=305)

stepen = create_znak('**',18.5,15,'orange')
stepen.place(x=170,y=305)

tochka = create_znak('.',2.6,15,'gray')
tochka.place(x=255,y=185,)
root.mainloop()