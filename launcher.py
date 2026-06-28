import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import testdata
import test
from tkinter import font
from tkinter import PhotoImage


def open_camera():
    test.detect_live_emotion()
# Code to open the camera goes here (you may use OpenCV or another library)


def open_file():
    file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.gif")])
    if file_path:
        image = Image.open(file_path)
        image.thumbnail((800, 800))  # Resizing the image to fit the window
        photo = ImageTk.PhotoImage(image)
        image_label.config(image=photo)
        image_label.image = photo  # Keep a reference to prevent garbage collection
        emotion = testdata.detect_image_emotion(file_path)
        # Create label
        # text_widget = tk.Text(root, )
        # text_widget.pack(pady=10)
        # text_widget.insert("end", f"emotion : {emotion}")
        label=tk.Label(root, text=f"emotion : {emotion}")
        label.pack(pady=10)
        

# Create the main window
root = tk.Tk()
root.title("FACE EMOTION DETECTION")
width = 1920
height = 1080
root.geometry(f"{width}x{height}")

bg_image = PhotoImage(file="background.png")
bg_image = bg_image.zoom(6, 2)  
bg_label = tk.Label(root, image=bg_image)
bg_label.place(relwidth=1, relheight=1) 

custom_font = font.Font(family="Helvetica", size=40, weight="bold")
label = tk.Label(root, text="FACE EMOTION RECOGNITION", font=custom_font,bg="silver")
label.place(x=350,y=100)

# Create buttons to open camera and choose a photo
camera_button = tk.Button(root, text="Open Camera", command=open_camera,height=10,width=20,bg="silver")
camera_button.place(x=700,y=400)

file_button = tk.Button(root, text="Choose Photo", command=open_file,height=10,width=20,bg="silver")
file_button.place(x=700,y=200)

# Create a label to display the chosen photo
image_label = tk.Label(root)
image_label.pack(pady=100)

# Run the main event loop
root.mainloop()
