from itertools import cycle
from PIL import Image, ImageTk
import time
import tkinter as tk

root=tk.Tk()
root.title("Image Slideshow Viewer")

#list  of image path
image_paths = [r"C:\Users\shagu\OneDrive\Desktop\WhatsApp Image 2025-08-30 at 19.06.51_2d743e15.jpg",
               r"C:\Users\shagu\OneDrive\Desktop\WhatsApp Image 2025-08-30 at 19.06.49_7be8e3e9.jpg",
               r"C:\Users\shagu\OneDrive\Desktop\WhatsApp Image 2025-08-30 at 19.06.50_c48b028a.jpg",
               r"C:\Users\shagu\OneDrive\Desktop\WhatsApp Image 2025-08-30 at 19.06.50_a2b57a0e.jpg",
               ]
#Resize the images to 1080*1080
image_size=(507,1005)
images=[Image.open(path).resize(image_size) for path in image_paths]
photo_images=[ImageTk.PhotoImage(image) for image in images]

label = tk.Label(root)
label.pack()


def update_image():
    for photo_image in photo_images:
        label.config(image=photo_image)
        label.update()
        time.sleep(3)## time 3 second

slidehow_cycle=cycle(photo_images)

def start_slideshow():
    for _ in range(len(image_paths)):
        update_image()

play_button = tk.Button(root, text='play slideshow', command=start_slideshow)
play_button.pack()

root.mainloop()## for continuously running the image