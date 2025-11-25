import tkinter
import base64
from tkinter import messagebox

def encode(key, clear):
    enc = []
    for i in range(len(clear)):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key, enc):
    dec = []
    enc = base64.urlsafe_b64decode(enc).decode()
    for i in range(len(enc)):
        key_c = key[i % len(key)]
        dec_c = chr((256 + ord(enc[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "".join(dec)

window = tkinter.Tk()
window.title("Secret Notes")
window.config(padx=100, pady=40,bg="white")


image = tkinter.PhotoImage(file="topsecret.png")

image_label = tkinter.Label(window, image=image)
image_label.pack(pady=20)

title_label = tkinter.Label(window, text="Enter your title")
title_label.config(font=("Arial", 20))
title_label.pack()

title_entry = tkinter.Entry(window)
title_entry.config(font=("Arial", 20))
title_entry.pack()

secret_label = tkinter.Label(window, text="Enter your secret")
secret_label.config(font=("Arial", 20))
secret_label.pack()

secret_text = tkinter.Text(window, height=15, width=25)
secret_text.config(font=("Arial", 20))
secret_text.pack()

masterkey_label = tkinter.Label(window, text="Enter your masterkey")
masterkey_label.config(font=("Arial", 20))
masterkey_label.pack()

masterkey_entry = tkinter.Entry(window)
masterkey_entry.config(font=("Arial", 20))
masterkey_entry.pack()

def deleteBoxMessage():
    title_entry.delete(0, tkinter.END)
    secret_text.delete(1.0, tkinter.END)
    masterkey_entry.delete(0, tkinter.END)

def saveFile(title_message, secret_message):
    with open("secret.txt", "a") as file:
        file.write(title_message)
        file.write("\n")
        file.write(secret_message)
        file.write("\n")

def saveEncryptMessage():
    if(title_entry.get() == "" or masterkey_entry.get() == "" or secret_text.get("1.0", tkinter.END) == ""):
        messagebox.showerror("Error", "Please enter all fields")
        return

    title_message=title_entry.get()
    secret_message=secret_text.get("1.0", tkinter.END)
    masterkey_message=masterkey_entry.get()
    encoded_message=encode(masterkey_message,secret_message)
    print(f"title: {title_message}, secret: {secret_message}, masterkey: {masterkey_message}, encoded_message: {encoded_message}")
    saveFile(title_message, encoded_message)
    deleteBoxMessage()

def decryptMessage():
    if(secret_text.get("1.0", tkinter.END) == "" or masterkey_entry.get() == ""):
        messagebox.showerror("Error", "Please enter all fields")
        return
    secret_message=secret_text.get("1.0", tkinter.END)
    masterkey_message=masterkey_entry.get()
    decoded_message=decode(masterkey_message,secret_message)
    print(f"decoded_message: {decoded_message}")
    secret_text.delete("1.0", tkinter.END)
    secret_text.insert("1.0", decoded_message)

saveEncrpytButton = tkinter.Button()
saveEncrpytButton.config(text="Save & Encrypt",font=("Arial", 20),command=saveEncryptMessage)
saveEncrpytButton.pack()

decryptButton = tkinter.Button(text="Decrypt", font=("Arial", 20),command=decryptMessage)
decryptButton.config(bg="dark blue")
decryptButton.pack()

tkinter.mainloop()