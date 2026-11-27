import datetime
import time
from playsound import playsound
from datetime import date
from datetime import time
import pandas as pd
data={
    'Item':[],
    'Date':[],
    'Time':[]
}
def DATE():
    d=int(input("Enter the day(dd): "))
    m=int(input("Enter the month(mm): "))
    y=int(input("Enter the year(yyyy): "))
    Date=date(y,m,d)
    data["Date"].append(Date)

def ip_time():
    h=int(input("Enter the hour(24-hr format): "))
    m=int(input("Enter the minute: "))
    return h,m

def Store_Time(h,m):
    Time=time(h,m,0)
    data["Time"].append(Time)

def ITEM():
    x=input("Enter todo item: ")
    data["Item"].append(x)

def alarm():
    h,m =ip_time()
    while True:
        current_time=datetime.datetime.now()
        hr=current_time.hour
        min=current_time.minute
        if (hr==h and min==m):
            playsound('alarm.mp3')
            break
   
while(True):
    print("****** MENU ******")
    print("1. Enter new item \U0001F5D2")
    print("2. Display to-do list \U0001F4D1")
    print("3. Set alarm ")
    print("4. Exit.. ")

    choice=int(input("Enter the choice: "))
    match(choice):
        case 1:
            ITEM()
            DATE()
            h,m=ip_time()
            Store_Time(h,m)
            print("Item added to the list successfully !")
            print("\n")
        case 2:
            df=pd.DataFrame(data)
            print(df)
            print("\n")
        case 3:
            alarm()
            print("Alarm process finished !")
        case 4:
            break
        case _:
            print("Invalid input ! \U0000274C")
            print("\n")