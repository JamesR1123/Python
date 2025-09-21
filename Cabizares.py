from tkinter import *
from tkinter.ttk import Treeview, Style

window = Tk()
window.title("Condo Rental")
window.geometry("600x350")

input_frame = Frame(window)
input_frame.pack(pady=10)

Label(input_frame, text="Condo Name").grid(row=0, column=0, padx=5, pady=5, sticky=W)
cName = StringVar()
Entry(input_frame, textvariable=cName, width=30).grid(row=0, column=1, padx=5, pady=5)

Label(input_frame, text="Rental Price").grid(row=1, column=0, padx=5, pady=5, sticky=W)
rPrice = StringVar()
Entry(input_frame, textvariable=rPrice, width=30).grid(row=1, column=1, padx=5, pady=5)

Label(input_frame, text="Tenant Name").grid(row=2, column=0, padx=5, pady=5, sticky=W)
tName = StringVar()
Entry(input_frame, textvariable=tName, width=30).grid(row=2, column=1, padx=5, pady=5)

Button(
    window,
    text="ADD RENTAL", bg="lightblue",
    command=lambda: (
        output.insert(
            "",
            "end",
            values=(cName.get(), rPrice.get(), tName.get())
        ),
        cName.set(""),
        rPrice.set(""),
        tName.set("")
    )
).pack(pady=(10, 20))

style = Style()
style.configure("Treeview", background="lightblue")
style.map("Treeview", background=[("selected", "lightyellow")], foreground=[("selected", "black")])

columns = ("condo", "price", "tenant")
output = Treeview(window, columns=columns, show="headings", height=5)
output.heading("condo", text="Condo Name")
output.heading("price", text="Rental Price")
output.heading("tenant", text="Tenant Name")

output.column("condo", anchor="center")
output.column("price", anchor="center")
output.column("tenant", anchor="center")

output.pack()
window.mainloop()