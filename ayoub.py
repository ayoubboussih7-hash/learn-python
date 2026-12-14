print(" ~~~~~~~~~~ login page ~~~~~~~~~~")

u = ("ayoub")
y = 12345
a = 0

while True :
    f = input("-usernaim : ")
    s = float(input("-password : "))
    if u == f and s == y :

        print("hello ayoub you can oppen")

        print(" ========== menu ========== ")
        print("-1 : calculator ")
        print("-2 : game play")
        print("-3 : password giniretor ")
        print("-4 : exit")
        choice = int(input("-choice : "))
        if choice == 1 :
            from tkinter import *

            root = Tk()
            root.title("calculator")
            root.geometry("300x400")
            root.resizable(0, 0)
            root.configure(bg="black")

            a = Entry(root, bd=10, width=30, font="arial 21 ", bg="lightGrey")
            a.pack()


            def click(number):
                a.insert(32, number)


            def add():
                a.insert(32, "+")


            def clear():
                a.delete(0, END)


            def equil():
                current = a.get()
                list = current.split("+")
                result = int(list[0]) + int(list[1])
                clear()
                a.insert(32, result)


            botn1 = Button(root, text="7", font="arial 19 bold", bg="grey", bd=10, padx=10, pady=5,
                           command=lambda: click(7)).place(x=10, y=70)

            botn2 = Button(root, text="0", font="arial 19 bold", bg="grey", bd=10, padx=10, pady=5,
                           command=lambda: click(0)).place(x=10, y=310)

            botn3 = Button(root, text="1", font="arial 19 bold", bg="grey", bd=10, padx=10, pady=5,
                           command=lambda: click(1)).place(x=10, y=230)

            botn4 = Button(root, text="2", font="arial 19 bold", bg="grey", bd=10, padx=10, pady=5,
                           command=lambda: click(2)).place(x=82, y=230)

            botn5 = Button(root, text="3", font="arial 19 bold", bg="grey", bd=10, padx=10, pady=5,
                           command=lambda: click(3)).place(x=153, y=230)

            botn6 = Button(root, text="4", font="arial 19 bold", bg="grey", bd=10, padx=10, pady=5,
                           command=lambda: click(4)).place(x=10, y=150)

            botn7 = Button(root, text="5", font="arial 19 bold", bg="grey", bd=10, padx=10, pady=5,
                           command=lambda: click(5)).place(x=82, y=150)

            botn8 = Button(root, text="6", font="arial 19 bold", bg="grey", bd=10, padx=10, pady=5,
                           command=lambda: click(6)).place(x=153, y=150)

            botn9 = Button(root, text="8", font="arial 19 bold", bg="grey", bd=10, padx=10, pady=5,
                           command=lambda: click(8)).place(x=82, y=70)

            botn0 = Button(root, text="9", font="arial 19 bold", bg="grey", bd=10, padx=10, pady=5,
                           command=lambda: click(9)).place(x=153, y=70)

            botnp = Button(root, text="+", font="arial 19 bold", bg="skyblue", bd=10, padx=10, pady=45,
                           command=add).place(x=226, y=70)

            botnc = Button(root, text="C", font="arial 19 bold", bg="crimson", bd=10, padx=10, pady=45,
                           command=clear).place(x=224, y=230)

            botns = Button(root, text="=", font="arial 19 bold", bg="khaki", bd=10, padx=45, pady=5,
                           command=equil).place(x=82, y=310)

            root.mainloop()
        elif choice == 2:
            print(" ========== game play ========== ")
            import random
            a = random.randint(1, 100)
            print("if you want to exit : 1")
            k = 0
            while True :
                choice = float(input("choice number : "))
                if choice > a :
                    print(" you hight")
                    k += 1
                elif choice < a :
                    print(" you down")
                    k += 1
                elif choice == a :
                    print(" you win")
                    k += 1
                    print("you do " , k)
        elif choice == 3 :
            import random
            import string
            print("if you want to exit : 1")
            while True :
                length = int(input("Password length: "))

                chars = string.ascii_letters + string.digits + string.punctuation

                password = ""
                if length == 1 :
                    print(" good by")
                    break

                for i in range( length ):
                    password += random.choice(chars)

                print("Password:", password)



        elif choice == 4:
            print(" ~~~~~~~~~~ good by  ~~~~~~~~~~~ ")

    else :
        print("try again")
        a += 1
        if a == 3 :
            print("you cant oppen")
            break