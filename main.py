import tkinter as tk
from tkinter import ttk
import os 
from PIL import Image, ImageTk

class ImageGallery:
    def __init__ (self,root:tk.Tk, image_folder:str):
        self.root = root
        self.root.title('Image Viewer')
        self.root.geometry("900x600")
        self.root.configure(bg = "#d9d9d9")

        # Load images from folder
        self.image_folder = image_folder
        self.image_paths = self.load_images()
        self.index = 0

        if not self.image_paths :
            raise ValueError("No images found in this specified folder !")
        
        # image display label
        self.image_label =tk.Label(root,bg="#d9d9d9")
        self.image_label.pack(expand=True)

        # navigation buttons
        button_frame = tk.Frame(root,bg="#d9d9d9")
        button_frame.pack(pady=10)

        self.prev_button = ttk.Button(button_frame,text="Previous",command=self.show_previous)
        self.prev_button.grid(row=0,column=0,padx=10)

        self.next_button = ttk.Button(button_frame,text="Next",command=self.show_next)
        self.next_button.grid(row=0,column=2,padx=10)

        self.close_button = ttk.Button(button_frame,text="Close",command=root.quit)
        self.close_button.grid(row=0,column=2,padx=10)

        self.show_image()

    def load_images(self):
        supported_formats = (".jpg",".jpeg",".png",".gif",".bmp")
        return[
            os.path.join(self.image_folder,file)
            for file in os.listdir(self.image_folder)
            if file.lower().endswith(supported_formats)
        ]
    
    def resize_image(self,img:Image.Image):
        max_width = 850
        max_height = 500
        image_ratio = img.width / img.height
        frame_ratio = max_width / max_height

        if image_ratio >frame_ratio :
            new_width = max_width
            new_width = int(max_width/image_ratio)
        
        else:
            new_height = max_height
            new_width = int(max_height*image_ratio)

        return img.resize((new_width,new_height),Image.LANCZOS)

    def show_image(self):
        image_path = self.image_paths[self.index]
        img = Image.open(image_path)
        img = self.resize_image(img)

        self.tk_image = ImageTk.PhotoImage(img)
        self.image_label.config(image = self.tk_image)

        self.root.title(f'Image Viewer: {os.path.basename(image_path)}')

    def show_next(self):
        if self.index < len(self.image_paths)-1:
            self.index+=1
            self.show_image()
        
    def show_previous(self):
        if self.index > 0:
            self.index-=1
            self.show_image()

if __name__ == "__main__":
    root = tk.Tk()
    folder_path = "images"
    app = ImageGallery(root,folder_path)
    root.mainloop()


    