from tkinter import *
from tkinter import messagebox
from random import choice, shuffle,randint


# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_letters = [choice(letters) for _ in range(randint(8,9))]
    numbers_letters = [choice(numbers) for _ in range(randint(2,4))]
    symbols_letters = [choice(symbols) for _ in range(randint(2,4))]

    password_list = password_letters + numbers_letters + symbols_letters
    shuffle(password_list)
    password = "".join(password_list)
    password_entry.insert(0,password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website_info = website_entry.get()
    email_info = email_entry.get()
    password_info = password_entry.get()
    if len(website_info) == 0 or len(password_info)==0:
        messagebox.showinfo(title= "Ooops...", message="Please makes sure you have not any fields empty.")
    else:
        with  open("data.txt", "a") as file:
            file.write(f"{website_info}|{email_info}|{password_info}\n")
            website_entry.delete(0,END)
            email_entry.delete(0, END)
            password_entry.delete(0, END)
# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)
canvas = Canvas(height=200, width=200)
#Load the image to the Canvas
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100,100,image= logo_img)
canvas.grid(row=0,column=1)

#Creating Label
website_label = Label(text="website:")
website_label.grid(row=1,column=0)
#
email_label = Label(text="Email/Username:")
email_label.grid(row=2,column=0)
#
password_label = Label(text="Password:")
password_label.grid(row=3,column=0)

##Entry
website_entry = Entry( width=50)
website_entry.grid(column=1,row=1,columnspan=2)
website_entry.focus()

email_entry = Entry(width=50)
email_entry.grid(row=2,column=1,columnspan=2)
email_entry.insert(0,"sevdebusra.bayrak@gmail.com")

password_entry = Entry(width=25)
password_entry.grid(row=3,column=1,columnspan=1)

##Button
generate_button = Button(text="Generate Button", width=15,command=generate_password)
generate_button.grid(row=3,column=2)

add_button = Button(text="Add" ,width=51,command=save)
add_button.grid(row=4,column=1,columnspan=2)









window.mainloop()