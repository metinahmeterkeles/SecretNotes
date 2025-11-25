import tkinter

window = tkinter.Tk()
window.title("Secret Notes")
window.config(padx=100, pady=40)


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

saveEncrpytButton = tkinter.Button()
saveEncrpytButton.config(text="Save & Encrypt",font=("Arial", 20))
saveEncrpytButton.pack()

decryptButton = tkinter.Button(text="Decrypt", font=("Arial", 20))
decryptButton.config(bg="dark blue")
decryptButton.pack()

tkinter.mainloop()