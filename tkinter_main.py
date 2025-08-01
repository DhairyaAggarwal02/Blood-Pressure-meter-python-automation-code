import tkinter as tk
from tkinter import *
from tkinter import filedialog
import pickle
import os
import cv2
from matplotlib import pyplot as plt
import numpy as np
from PIL import Image,ImageTk
import time

def writeToFile():
    pass
         
def openFile():
    file_path=filedialog.askopenfilename(title="open file")
    os.startfile(file_path)

def openForms():
    forms=Toplevel()
    forms.geometry("700x700")
    forms.title("Fill Detils About Device")
    forms.iconbitmap(r"C:\Users\PRIYANSHU\Downloads\npl-csir.ico")

    global manufacturer
    manufacturer=StringVar()
    #deviceNumber=IntVar()

    label1=Label(forms,text="Name of manufacturer").pack()
    entry1=Entry(forms,textvariable=manufacturer).pack()
    button1=Button(forms,text="Save to file",command=writeToFile).pack()
'''        
def startCamera():
    imageFrame = tk.Frame(main_screen, width=200, height=300)
    imageFrame.pack()

    #Capture video frames
    lmain = tk.Label(imageFrame)
    lmain.pack()
    cap = cv2.VideoCapture(0)
    def show_frame():
        ret,frame = cap.read()
        frame = cv2.flip(frame, 1)
        cv2image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGBA)
        img = Image.fromarray(cv2image)
        imgtk = ImageTk.PhotoImage(image=img)
        lmain.imgtk = imgtk
        lmain.configure(image=imgtk)
        lmain.after(10, show_frame)      
    show_frame()
'''

def startCamera():
    myFrame=LabelFrame(main_screen,text="Video",padx=5,pady=5)
    myFrame.pack(padx=10,pady=10)
    cap=cv2.VideoCapture(0)
    while True:
        ret,frame=cap.read()
        cv2.imshow("frame",frame)
        #fc=cv2.cvtColor(frame,cv2.COLOR_BGR2RGBA)
        cap.release()
    
    




    
def takeROI():
    pass
    
    

    
main_screen=Tk()
main_screen.title("NPL-CSIR Project")
main_screen.iconbitmap(r"C:\Users\PRIYANSHU\Downloads\npl-csir.ico")
main_screen.geometry("1000x700")
my_menu= Menu(main_screen)
main_screen.config(menu=my_menu)
file_menu= Menu(my_menu)
my_menu.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="Open File",command=openFile)
file_menu.add_separator()
file_menu.add_command(label="Exit",command=main_screen.destroy)




startCamera()


    
btn1=Button(main_screen,text="Device Details",command=openForms).pack()

btn3=Button(main_screen,text="ROI",command=takeROI).pack()



mainloop()

