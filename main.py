#Password checker + generator

import random
import string
import tkinter as tk
from tkinter import messagebox

specialChars = "!@#$%^&*()-_=+[{]}\\|;:'\",<.>/?`~"


def checkPassword(userInput):

    if len(userInput) < 12:
        messagebox.showerror("Error", "Password must be at least 12 characters long.")
        return False
    elif not any(char.isdigit() for char in userInput):
        messagebox.showerror("Error", "Password must contain at least one number.")
        return False
    elif not any(char.isupper() for char in userInput):
        messagebox.showerror("Error", "Password must contain at least one uppercase letter.")
        return False
    elif not any(char.islower() for char in userInput):
        messagebox.showerror("Error", "Password must contain at least one lowercase letter.")
        return False
    elif not any(char in specialChars for char in userInput):
        messagebox.showerror("Error", "Password must contain at least one special character.")
        return False
    else:
        messagebox.showinfo("Success", "Password is valid.\nYour password is: " + userInput)
        return True


def generatePassword():

    passwordOk = False

    while passwordOk == False:

        password = ""
        password += random.choice(string.ascii_uppercase)
        password += random.choice(string.ascii_lowercase)
        password += random.choice(string.digits)
        password += random.choice(specialChars)

        while len(password) < 12:
            password += random.choice(string.ascii_letters + string.digits + specialChars)

        passwordList = list(password)
        random.shuffle(passwordList)
        password = "".join(passwordList)

        if len(password) >= 12 and any(c.isdigit() for c in password) and any(c.isupper() for c in password) and any(c.islower() for c in password) and any(c in specialChars for c in password):
            passwordOk = True

    entryField.delete(0, tk.END)
    entryField.insert(0, password)
    messagebox.showinfo("Generated", "Generated password: " + password)


def manualCheck():
    userInput = entryField.get()
    checkPassword(userInput)


def showManualMode():
    label.config(text="Enter your password and click 'Check':")
    entryField.delete(0, tk.END)
    checkButton.pack(pady=5)
    genButton.pack_forget()


def showGenerateMode():
    label.config(text="Click 'Generate' for a random password:")
    entryField.delete(0, tk.END)
    genButton.pack(pady=5)
    checkButton.pack_forget()


running = True

root = tk.Tk()
root.title("Password checker")
root.geometry("400x250")

topFrame = tk.Frame(root)
topFrame.pack(pady=10)

manualBtn = tk.Button(topFrame, text="Create password manually", command=showManualMode)
manualBtn.pack(side=tk.LEFT, padx=5)

autoBtn = tk.Button(topFrame, text="Generate password", command=showGenerateMode)
autoBtn.pack(side=tk.LEFT, padx=5)

label = tk.Label(root, text="Pick one of the options above.")
label.pack(pady=10)

entryField = tk.Entry(root, width=30)
entryField.pack(pady=5)

checkButton = tk.Button(root, text="Check", command=manualCheck)
genButton = tk.Button(root, text="Generate", command=generatePassword)

root.mainloop()