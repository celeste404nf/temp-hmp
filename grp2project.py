import customtkinter as tk
import pandas
import datetime


df = pandas.read_csv('main.csv')
df = df.astype('object')
print(df)



def popUp(mesg):
    Pop = tk.CTkToplevel(app)
    Pop.geometry("400x400")
    Pop.title("Notice")
    Pop.grab_set()
    toptext = tk.CTkLabel(Pop, text=mesg)
    toptext.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
    closetoptext = tk.CTkLabel(Pop, text="You may now close this window")
    closetoptext.place(relx=0.5, rely=0.65, anchor=tk.CENTER)
    

 
def timeTillCheckOut(nightStays, checkInDate):
    checkOutDate = checkInDate + datetime.timedelta(days=nightStays)
    if checkOutDate > datetime.datetime.today():
        return (checkOutDate - datetime.datetime.today()).days
    return 0



def CheckRoom():
    CheckRoomInput = tk.CTkInputDialog(text="Type In the Room Number:", title="Check Room", entry_fg_color = "#5C3441", button_fg_color="#BD3864", button_hover_color="#E81E61", button_text_color="white", entry_border_color="#BD3864")
    RecievedInput = CheckRoomInput.get_input()
    CheckRoomResult = tk.CTkToplevel(app)
    CheckRoomResult.geometry("500x500")
    CheckRoomResult.title("Checked Room")
    CheckRoomResult.grab_set()
    df = pandas.read_csv('main.csv')
    df = df.astype('object')
    print(df)
    FoundRoom = df["Room No."] == RecievedInput
    if FoundRoom.any() == False:
        CheckRoomTxt = tk.CTkLabel(CheckRoomResult, text="Room does not exist.")
        CheckRoomTxt.place(relx = 0.5, rely = 0.5, anchor=tk.CENTER)
    elif df.loc[FoundRoom, "Occupied/Not Ready"].item() == "No":
        CheckRoomTxt = tk.CTkLabel(CheckRoomResult, text="Room is vacant.")
        CheckRoomTxt.place(relx = 0.5, rely = 0.5, anchor=tk.CENTER)
    elif df.loc[FoundRoom, "Main Guest"].item() == "NIL":
        CheckRoomTxt = tk.CTkLabel(CheckRoomResult, text="Room is vacant But Not Ready.")
        CheckRoomTxt.place(relx = 0.5, rely = 0.5, anchor=tk.CENTER)
    else:
        CheckRoomTxt = tk.CTkLabel(CheckRoomResult, text=f"""       Room Number: {df.loc[FoundRoom, "Room No."].item()}({df.loc[FoundRoom, "Suite"].item()}),
        Name: {df.loc[FoundRoom, "Main Guest"].item()}, 
        Number of Adults: {"None" if str(df.loc[FoundRoom, "No. of Adults"].item()) in ("0", "nan") or pandas.isna(df.loc[FoundRoom, "No. of Adults"].item()) else df.loc[FoundRoom, "No. of Adults"].item()},
        Number of Children: {"None" if str(df.loc[FoundRoom, "No. of Children"].item()) in ("0", "nan") or pandas.isna(df.loc[FoundRoom, "No. of Children"].item()) else df.loc[FoundRoom, "No. of Children"].item()},
        Breakfast Included: {df.loc[FoundRoom, "Breakfast Included"].item()}
        Dinner Included: {df.loc[FoundRoom, "Dinner Included"].item()} 
        {timeTillCheckOut(df.loc[FoundRoom, "Nights Staying"].item(), datetime.datetime.strptime(df.loc[FoundRoom, "Check in Date"].item(), '%Y-%m-%d'))} Nights Left Before Check Out.""")
        CheckRoomTxt.place(relx = 0.5, rely = 0.5, anchor=tk.CENTER)



def CheckIn():
    df = pandas.read_csv('main.csv')
    df = df.astype('object')
    print(df)
    nam = guestname_entry.get()
    adl = guestnum_entry.get()
    chl = childnum_entry.get()
    suit = suite_var.get()
    brek = break_var.get()
    din = dinn_var.get()
    nig = nights_entry.get()
    for i in range(0, 24):
        if df.loc[i, "Occupied/Not Ready"] == "No" and df.loc[i, "Suite"] == suit:
            df.loc[i, "Occupied/Not Ready"] = "Yes"
            df.loc[i, "Main Guest"] = nam
            df.loc[i, "No. of Adults"] = adl
            df.loc[i, "No. of Children"] = chl
            df.loc[i, "Breakfast Included"] = brek
            df.loc[i, "Dinner Included"] = din
            df.loc[i, "Nights Staying"] = nig
            df.loc[i, "Check in Date"] = datetime.datetime.today().strftime('%Y-%m-%d')
            df.to_csv("main.csv", index=False) 
            popUp(f"{nam} is successfully checked into Room {df.loc[i, 'Room No.']}!")
            return True



def CleanRoom():
    CleanRoomInput = tk.CTkInputDialog(text="Type In the Room Number:", title="Clean Room", entry_fg_color = "#5C3441", button_fg_color="#BD3864", button_hover_color="#E81E61", button_text_color="white", entry_border_color="#BD3864")
    RecievedInput = CleanRoomInput.get_input()
    CleanRoomResult = tk.CTkToplevel(app)
    CleanRoomResult.geometry("500x500")
    CleanRoomResult.title("Clean Room")
    CleanRoomResult.grab_set()
    df = pandas.read_csv('main.csv')
    df = df.astype('object')
    print(df)
    FoundRoom = df["Room No."] == RecievedInput
    if FoundRoom.any() == False:
        CheckRoomTxt = tk.CTkLabel(CleanRoomResult, text="Room does not exist.")
        CheckRoomTxt.place(relx = 0.5, rely = 0.5, anchor=tk.CENTER)
    elif df.loc[FoundRoom, "Main Guest"].item() != "NIL":
        CheckRoomTxt = tk.CTkLabel(CleanRoomResult, text="Room is still occupied")
        CheckRoomTxt.place(relx = 0.5, rely = 0.5, anchor=tk.CENTER)
    else:
        df.loc[FoundRoom, "Main Guest"] = "NIL"
        df.loc[FoundRoom, "No. of Adults"] = 0
        df.loc[FoundRoom, "No. of Children"] = 0
        df.loc[FoundRoom, "Breakfast Included"] = "No"
        df.loc[FoundRoom, "Dinner Included"] = "No"
        df.loc[FoundRoom, "Nights Staying"] = 0
        df.loc[FoundRoom, "Occupied/Not Ready"] = "No"
        df.loc[FoundRoom, "Check in Date"] = 0
        df.to_csv("main.csv", index=False)
        print(df)
        CheckRoomTxt = tk.CTkLabel(CleanRoomResult, text=f"Room {RecievedInput} is cleaned and ready to be used again!")
        CheckRoomTxt.place(relx = 0.5, rely = 0.5, anchor=tk.CENTER)



def ChangeRoom():
    FromRoomInput = tk.CTkInputDialog(text="Type In the Room Number:", title="Change Room", entry_fg_color = "#5C3441", button_fg_color="#BD3864", button_hover_color="#E81E61", button_text_color="white", entry_border_color="#BD3864")
    RecievedInput = FromRoomInput.get_input()
    df = pandas.read_csv('main.csv')
    df = df.astype('object')
    print(df)
    FoundFromRoom = df["Room No."] == RecievedInput
    if FoundFromRoom.any() == False:
        FromRoomResult = tk.CTkToplevel(app)
        FromRoomResult.geometry("500x500")
        FromRoomResult.title("Clean Room")
        FromRoomResult.grab_set()
        CheckRoomTxt = tk.CTkLabel(FromRoomResult, text="Room does not exist.")
        CheckRoomTxt.place(relx = 0.5, rely = 0.5, anchor=tk.CENTER)
    a = df.loc[FoundFromRoom, "Main Guest"].item()
    ToRoomInput = tk.CTkInputDialog(text=f"Where would {a} like to change to?", title="Change Room", entry_fg_color = "#5C3441", button_fg_color="#BD3864", button_hover_color="#E81E61", button_text_color="white", entry_border_color="#BD3864")
    RecievedInput = ToRoomInput.get_input()
    df = pandas.read_csv('main.csv')
    df = df.astype('object')
    print(df)
    FoundToRoom = df["Room No."] == RecievedInput
    FoundToResult = tk.CTkToplevel(app)
    FoundToResult.geometry("500x500")
    FoundToResult.title("Clean Room")
    FoundToResult.grab_set()
    if FoundToRoom.any() == False:
        CheckRoomTxt = tk.CTkLabel(FoundToResult, text="Room does not exist.")
        CheckRoomTxt.place(relx = 0.5, rely = 0.5, anchor=tk.CENTER)
    elif df.loc[FoundToRoom, "Occupied/Not Ready"].item() == "Yes":
        CheckRoomTxt = tk.CTkLabel(FoundToResult, text="Room is still occupied or not ready.")
        CheckRoomTxt.place(relx = 0.5, rely = 0.5, anchor=tk.CENTER)
    else:
        df.loc[FoundToRoom, "Main Guest"] = df.loc[FoundFromRoom, "Main Guest"].item()
        df.loc[FoundFromRoom, "Main Guest"] = "NIL"
        df.loc[FoundToRoom, "No. of Adults"] = df.loc[FoundFromRoom, "No. of Adults"].item()
        df.loc[FoundToRoom, "No. of Children"] = df.loc[FoundFromRoom, "No. of Children"].item()
        df.loc[FoundToRoom, "Breakfast Included"] = df.loc[FoundFromRoom, "Breakfast Included"].item()
        df.loc[FoundToRoom, "Dinner Included"] = df.loc[FoundFromRoom, "Dinner Included"].item()
        df.loc[FoundToRoom, "Nights Staying"] = df.loc[FoundFromRoom, "Nights Staying"].item()
        df.loc[FoundToRoom, "Occupied/Not Ready"] = "Yes"
        df.loc[FoundToRoom, "Check in Date"] = df.loc[FoundFromRoom, "Check in Date"].item()
        df.to_csv("main.csv", index=False) 
        print(df)
        CheckRoomTxt = tk.CTkLabel(FoundToResult, text=f"{a} is now in Room {df.loc[FoundToRoom, 'Room No.'].item()}")
        CheckRoomTxt.place(relx = 0.5, rely = 0.5, anchor=tk.CENTER)
        



def CheckOut():
    CheckOutInput = tk.CTkInputDialog(text="Type In the Room Number:", title="Check Out", entry_fg_color = "#5C3441", button_fg_color="#BD3864", button_hover_color="#E81E61", button_text_color="white", entry_border_color="#BD3864")
    RecievedInput = CheckOutInput.get_input()
    df = pandas.read_csv('main.csv')
    df = df.astype('object')
    print(df)
    CheckOutRoom = df["Room No."] == RecievedInput
    CheckOutResult = tk.CTkToplevel(app)
    CheckOutResult.geometry("500x500")
    CheckOutResult.title("Clean Room")
    CheckOutResult.grab_set()
    if CheckOutRoom.any() == False:
        CheckRoomTxt = tk.CTkLabel(CheckOutResult, text="Room does not exist.")
        CheckRoomTxt.place(relx = 0.5, rely = 0.5, anchor=tk.CENTER)
    else:
        a = df.loc[CheckOutRoom, "Main Guest"].item()
        df.loc[CheckOutRoom, "Main Guest"] = "NIL"
        df.to_csv("main.csv", index=False)
        print(df)
        CheckRoomTxt = tk.CTkLabel(CheckOutResult, text=f"{a} has sucessfully checked out of Room {df.loc[CheckOutRoom, 'Room No.'].item()}!")
        CheckRoomTxt.place(relx = 0.5, rely = 0.5, anchor=tk.CENTER)



app = tk.CTk()
app.title("Hotel Management System 10A Group Project")
app.geometry("1000x500")
app.resizable(0, 0)
tk.set_appearance_mode("dark")



var = tk.StringVar()
hotel_label = tk.CTkLabel(app, textvariable=var, font=("Bauhaus 93", 31, "normal"), text_color="#E81E61")
var.set("RAINY DESERT RESORTS MANAGING SOFTWARE")
hotel_label.pack()



var = tk.StringVar()
credit_label = tk.CTkLabel(app, textvariable=var, font=("Arial", 13, "normal"), text_color="#BD3864")
var.set("Made by Ishaan, Sadhil, Sailikith, Devashri and Dhyaan")
credit_label.pack()



guestname_entry = tk.CTkEntry(master=app, placeholder_text="Guest Name", height=30, width=500, fg_color = "#5C3441", text_color="white", border_color="#BD3864", placeholder_text_color="white")
guestname_entry.place(relx=0.5, rely=0.2, anchor=tk.CENTER)



guestnum_entry = tk.CTkEntry(master=app, placeholder_text="Adult Num.", height=30, width=100, fg_color = "#5C3441", text_color="white", border_color="#BD3864", placeholder_text_color="white")
guestnum_entry.place(relx=0.3, rely=0.3, anchor=tk.CENTER)



childnum_entry = tk.CTkEntry(master=app, placeholder_text="Child Num.", height=30, width=100, fg_color = "#5C3441", text_color="white", border_color="#BD3864", placeholder_text_color="white")
childnum_entry.place(relx=0.425, rely=0.3, anchor=tk.CENTER)



suite_var = tk.StringVar(value="Regular")
regularsuite = tk.CTkRadioButton(master=app, text="Regular Suite", border_color="#BD3864", hover_color="#E81E61", fg_color="#BD3864", variable=suite_var, value="Regular")
regularsuite.place(relx=0.5, rely=0.3, anchor=tk.W)
premiumsuite = tk.CTkRadioButton(master=app, text="Premium Suite", border_color="#BD3864", hover_color="#E81E61", fg_color="#BD3864", variable=suite_var, value="Premium")
premiumsuite.place(relx=0.5, rely=0.375, anchor=tk.W)
luxurysuite = tk.CTkRadioButton(master=app, text="Luxury Suite", border_color="#BD3864", hover_color="#E81E61", fg_color="#BD3864", variable=suite_var, value="Luxury")
luxurysuite.place(relx=0.5, rely=0.45, anchor=tk.W)



break_var = tk.StringVar(value="No")
breakfast = tk.CTkCheckBox(master=app, text="Breakfast Included", border_color="#BD3864", hover_color="#E81E61", fg_color="#BD3864", variable=break_var, onvalue="Yes", offvalue="No")
breakfast.place(relx=0.65, rely=0.3, anchor=tk.W)
dinn_var = tk.StringVar(value="No")
dinner = tk.CTkCheckBox(master=app, text="Dinner Included", border_color="#BD3864", hover_color="#E81E61", fg_color="#BD3864", variable=dinn_var, onvalue="Yes", offvalue="No")
dinner.place(relx=0.65, rely=0.375, anchor=tk.W)



nights_entry = tk.CTkEntry(master=app, placeholder_text="Nights Staying", height=30, width=225, fg_color = "#5C3441", text_color="white", border_color="#BD3864", placeholder_text_color="white")
nights_entry.place(relx=0.25, rely=0.4, anchor=tk.W)



def MakeButton(buttonName, cumnd):
    return tk.CTkButton(master=app, text=buttonName, fg_color="#BD3864", hover_color="#E81E61", text_color="white", height=45, command=cumnd)



button1 = MakeButton("Check In", CheckIn)
button1.place(relx=0.1, rely=0.9, anchor=tk.CENTER)

button2 = MakeButton("Check Room", CheckRoom)
button2.place(relx=0.3, rely=0.9, anchor=tk.CENTER)

button3 = MakeButton("Clean Room", CleanRoom)
button3.place(relx=0.5, rely=0.9, anchor=tk.CENTER)

button4 = MakeButton("Change Room", ChangeRoom)
button4.place(relx=0.7, rely=0.9, anchor=tk.CENTER)

button5 = MakeButton("Check Out", CheckOut)
button5.place(relx=0.9, rely=0.9, anchor=tk.CENTER)




app.mainloop()
