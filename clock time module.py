from tkinter import Tk, Label #Create a GUI window  #Writing text on the GUI window
import time #Import time module to work with time-related functions

root = Tk() #Initialize the GUI window
root.title("Clock") #Set the title of the window

def present_time(): #Function to display current time
    dispaly_time = time.strftime('%H:%M:%S') #Get current time in HH:MM:SS AM/PM format
    digi_clock.config(text=dispaly_time) #Update the label with the current time
    digi_clock.after(200, present_time) #Call this function again after 200 milliseconds

digi_clock = Label(root, font=('arial', 150, 'bold'), bg='black', fg='white') #Create a label to display the time
digi_clock.pack() #Pack the label into the window

present_time() #Call the function to start displaying the time

root.mainloop() #Dispalyin output
#%I for 12hr format