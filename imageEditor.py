import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk, ImageFilter


class IzzyEditorApp:
    # Main application class that manages the GUI and image state
    def __init__(self, root):
        # Initialize main window
        self.root = root
        self.root.title("Izzy Editing App")
        self.root.geometry("1000x600")
        self.root.configure(bg="#e6f7ff")

        # Image state:
        # - `original_image`: the image as loaded from disk (used for reset)
        # - `image`: current working image (modified by filters)
        # - `image_tk`: Tk-compatible PhotoImage for display
        self.original_image = None
        self.image = None
        self.image_tk = None

        # Build UI widgets (buttons, frames, label)
        self.create_widgets()

    def load_image(self):
        # Ask the user to pick an image file. The `filetypes` parameter
        # tells the dialog which extensions to show.
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", ("*.jpg", "*.jpeg", "*.png", "*.bmp", "*.gif"))])

        # If the user selected a file, open it with Pillow and keep an
        # original copy so we can revert edits later.
        if file_path:
            self.original_image = Image.open(file_path)
            self.image = self.original_image.copy()
            self.display_image()

    def display_image(self):
        # Resize image for display while preserving aspect ratio, then
        # convert to `ImageTk.PhotoImage` which Tkinter can display.
        if self.image:
            aspect_ratio = self.image.width / self.image.height
            new_width = 600
            new_height = 400
            resized = self.image.resize((new_width, new_height), Image.LANCZOS)
            self.image_tk = ImageTk.PhotoImage(resized)
            self.image_label.config(image=self.image_tk)
            # Store reference on the widget to prevent garbage collection
            self.image_label.image = self.image_tk

    def apply_filter(self, filter_type):
        # Apply a Pillow `ImageFilter` to the current image and update view
        if self.image:
            self.image = self.image.filter(filter_type)
            self.display_image()

    def reset_image(self):
        # Revert any edits by restoring a copy of the original loaded image
        if self.original_image:
            self.image = self.original_image.copy()
            self.display_image()

    def save_image(self):
        # Prompt the user for a save location and write the current image.
        if self.image:
            file_path = filedialog.asksaveasfilename(defaultextension=".png",
                                                     filetypes=(("PNG FILES", "*.png"), ("JPEG FILES", "*.jpg"), ("ALL FILES", "*.*")))
            if file_path:
                self.image.save(file_path)
                messagebox.showinfo("Success", "Image saved successfully!")

    def create_widgets(self):
        # Load button: opens a file dialog to pick an image
        self.load_button = tk.Button(self.root, text="Load Image", command=self.load_image, bg="#007bff",
                                     fg="white", font=("Arial", 12), padx=10, pady=5)
        self.load_button.pack(pady=10)

        # Label where the image is shown
        self.image_label = tk.Label(self.root, bg="#e6f7ff")
        self.image_label.pack(pady=10)

        # Frame to hold filter buttons
        self.filters_frame = tk.Frame(self.root, bg="#e6f7ff")
        self.filters_frame.pack(pady=20)

        # List of available filters shown to the user
        filters = [
            ("Blur", ImageFilter.BLUR),
            ("Contour", ImageFilter.CONTOUR),
            ("Edge Enhance", ImageFilter.EDGE_ENHANCE),
            ("Emboss", ImageFilter.EMBOSS),
            ("Sharpen", ImageFilter.SHARPEN),
            ("Smooth", ImageFilter.SMOOTH),
            ("Color3DLUT", ImageFilter.Color3DLUT),
        ]

        # Create buttons for each filter. The lambda captures `filter_type`
        # so clicking the button calls `apply_filter` with the right value.
        for name, filter_type in filters:
            tk.Button(self.filters_frame, text=name, command=lambda ft=filter_type: self.apply_filter(ft),
                      bg="#007bff", fg="white", font=("Arial", 12), padx=10, pady=5).pack(side="left", padx=10, pady=5)

        # Bottom frame for reset and save actions
        self.buttons_frame = tk.Frame(self.root, bg="#e6f7ff")
        self.buttons_frame.pack(pady=20)

        # Reset returns the working image to the original loaded image
        self.reset_button = tk.Button(self.buttons_frame, text="Reset Image", command=self.reset_image,
                                      bg="#17a2b8", fg="white", font=("Arial", 12), padx=10, pady=5)
        self.reset_button.pack(side="left", padx=10)

        # Save writes the current image to disk
        self.save_button = tk.Button(self.buttons_frame, text="Save Image", command=self.save_image,
                                     bg="#257625", fg="white", font=("Arial", 12), padx=10, pady=5)
        self.save_button.pack(side="left", padx=10)


if __name__ == "__main__":
    root = tk.Tk()
    app = IzzyEditorApp(root)
    root.mainloop()