from tkinter import * #pip install tkinter
from PIL import Image,ImageTk,ImageSequence #pip install Pillow
import time
import winsound   # ✅ built-in (no install needed)

root = Tk()
root.geometry("1500x800")

def play_gif():
    root.lift()
    root.attributes("-topmost",True)
    global img
    img = Image.open("aiii.gif")
    lbl = Label(root)
    lbl.place(x=0,y=0)
    # 🔊 Play sound (optional)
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

play_gif()
root.mainloop()