import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import os


class ImageToPDFConverter:

    def __init__(self, root):
        self.root = root
        self.root.title("Image to PDF Converter")
        self.root.geometry("500x400")

        self.image_paths = []

        self.initialize_ui()

    # ---------------- UI ---------------- #
    def initialize_ui(self):

        title = tk.Label(
            self.root,
            text="Image to PDF Converter",
            font=("Helvetica", 18, "bold")
        )
        title.pack(pady=15)

        select_btn = tk.Button(
            self.root,
            text="Select Images",
            command=self.select_images,
            width=20,
            bg="#4CAF50",
            fg="white"
        )
        select_btn.pack(pady=10)

        convert_btn = tk.Button(
            self.root,
            text="Convert to PDF",
            command=self.convert_to_pdf,
            width=20,
            bg="#2196F3",
            fg="white"
        )
        convert_btn.pack(pady=10)

        self.status_label = tk.Label(
            self.root,
            text="No images selected",
            fg="gray"
        )
        self.status_label.pack(pady=20)

    # ---------------- Select Images ---------------- #
    def select_images(self):

        files = filedialog.askopenfilenames(
            title="Select Image Files",
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg *.bmp *.gif")
            ]
        )

        if files:
            self.image_paths = list(files)
            self.status_label.config(
                text=f"{len(self.image_paths)} images selected"
            )

    # ---------------- Convert ---------------- #
    def convert_to_pdf(self):

        if not self.image_paths:
            messagebox.showerror("Error", "Please select images first.")
            return

        save_path = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
            title="Save PDF As"
        )

        if not save_path:
            return

        try:
            images = []

            for path in self.image_paths:
                img = Image.open(path)

                # Convert all images to RGB
                if img.mode != "RGB":
                    img = img.convert("RGB")

                images.append(img)

            # Save first image + append others
            images[0].save(
                save_path,
                save_all=True,
                append_images=images[1:]
            )

            messagebox.showinfo(
                "Success",
                f"PDF created successfully!\nSaved at:\n{save_path}"
            )

        except Exception as e:
            messagebox.showerror("Error", str(e))


# ---------------- Main ---------------- #
def main():
    root = tk.Tk()
    app = ImageToPDFConverter(root)
    root.mainloop()


if __name__ == "__main__":
    main()