from tkinter import *
from PIL import Image, ImageTk, ImageSequence
import time
import winsound

def play_gif():
    root = Tk()   # ✅ MOVE inside function
    root.geometry("1500x800")
    root.lift()
    root.attributes("-topmost", True)

    img = Image.open("aiii.gif")
    lbl = Label(root)
    lbl.place(x=0, y=0)

    try:
        winsound.PlaySound("ai_music.wav", winsound.SND_ASYNC)
    except:
        pass

    for frame in ImageSequence.Iterator(img):
        frame = frame.resize((1500, 800))
        frame = ImageTk.PhotoImage(frame)
        lbl.config(image=frame)
        root.update()
        time.sleep(0.05)

    root.destroy()