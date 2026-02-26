import os
import sys
import threading
import customtkinter as ctk
from tkinter import filedialog, messagebox
from logic import init_dependencies, process_pdf
import subprocess
import sys
import subprocess

# --- START OF FIX: Prevent Subprocess Flashing ---
if sys.platform.startswith("win"):
    # Save the original Popen so we don't break it
    _original_Popen = subprocess.Popen

    class Popen(_original_Popen):
        def __init__(self, *args, **kwargs):
            # Check if startupinfo is already provided
            startupinfo = kwargs.get('startupinfo')
            
            # If not, create one that suppresses the window
            if startupinfo is None:
                startupinfo = subprocess.STARTUPINFO()
                startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
                # SW_HIDE = 0
                startupinfo.wShowWindow = 0
                kwargs['startupinfo'] = startupinfo
            
            super().__init__(*args, **kwargs)

    # Override the standard library's Popen with our hidden version
    subprocess.Popen = Popen


# Initialize dependencies
init_dependencies()

class OCRApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Portable PDF OCR")
        self.root.geometry("600x400")
        self.root.minsize(600, 400)

        # Configure customtkinter appearance
        ctk.set_appearance_mode("System")  # Use system appearance (Light/Dark)
        ctk.set_default_color_theme("blue")

        self.file_path = None
        self.output_name = None
        self.status_msg = ctk.StringVar(value="Ready")
        self.is_running = False

        # --- UI Layout ---
        self.frame_top = ctk.CTkFrame(root, corner_radius=10)
        self.frame_top.pack(padx=20, pady=20, fill="x")

        self.btn_browse = ctk.CTkButton(
            self.frame_top,
            text="Select PDF File",
            command=self.browse_file,
            font=("Segoe UI", 14),
            corner_radius=10
        )
        self.btn_browse.pack(fill="x", pady=10, padx=10)

        self.lbl_selected_file = ctk.CTkLabel(
            self.frame_top,
            text="No file selected",
            font=("Segoe UI", 14),
            text_color="gray"
        )
        self.lbl_selected_file.pack(fill="x", pady=10, padx=10)

        self.btn_save = ctk.CTkButton(
            self.frame_top,
            text="Set Save File Name",
            command=self.set_save_name,
            font=("Segoe UI", 14),
            corner_radius=10
        )
        self.btn_save.pack(fill="x", pady=10, padx=10)
        self.frame_progress = ctk.CTkFrame(root, corner_radius=10)
        self.frame_progress.pack(padx=20, pady=10, fill="x")

        self.lbl_status = ctk.CTkLabel(
            self.frame_progress,
            textvariable=self.status_msg,
            font=("Segoe UI", 14),
            text_color="gray"
        )
        self.lbl_status.pack(fill="x", pady=10, padx=10)

        self.progress_bar = ctk.CTkProgressBar(self.frame_progress, height=10)
        self.progress_bar.pack(fill="x", pady=10, padx=10)
        self.progress_bar.set(0)

        self.btn_start = ctk.CTkButton(
            root,
            text="Start Conversion",
            command=self.start_thread,
            font=("Segoe UI", 16, "bold"),
            fg_color="#1f6aa5",
            hover_color="#144870",
            corner_radius=10,
            height=50
        )
        self.btn_start.pack(padx=20, pady=20, fill="x")

    def browse_file(self):
        filename = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
        if filename:
            self.file_path = filename
            self.output_name = os.path.basename(filename)  # Default output name is the same as the input file name
            self.lbl_selected_file.configure(text=f"Selected: {os.path.basename(filename)}")
            self.status_msg.set(f"Selected: {os.path.basename(filename)}")

    def set_save_name(self):
        if not self.file_path:
            messagebox.showwarning("Warning", "Please select a file first.")
            return

        default_name = self.output_name
        save_name = filedialog.asksaveasfilename(
            initialfile=default_name,
            defaultextension=".pdf",
            filetypes=[("PDF Files", "*.pdf")]
        )
        if save_name:
            self.output_name = os.path.basename(save_name)
            self.status_msg.set(f"Save as: {self.output_name}")

    def start_thread(self):
        if not self.file_path:
            messagebox.showwarning("Warning", "Please select a file first.")
            return

        if not self.output_name:
            messagebox.showwarning("Warning", "Please set a save file name.")
            return

        if self.is_running: return

        self.is_running = True
        self.btn_start.configure(state="disabled", text="Processing...")
        self.progress_bar.set(0)

        thread = threading.Thread(target=self.run_ocr_process)
        thread.daemon = True
        thread.start()

    def run_ocr_process(self):
        input_path = self.file_path
        output_path = os.path.join(os.path.dirname(input_path), self.output_name)

        try:
            def progress_callback(message, progress=None):
                self.update_status(message, progress)

            self.update_status("Initializing OCR engine...")
            process_pdf(input_path, progress_callback, output_path)

            self.update_status("Done!", 1.0)
            messagebox.showinfo("Success", f"File Saved Successfully:\n{output_path}")

            # Open the saved file
            self.open_file(output_path)

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
            self.update_status("Error occurred.")

        finally:
            self.is_running = False
            self.root.after(0, lambda: self.btn_start.configure(state="normal", text="Start Conversion"))

    def update_status(self, message, progress=None):
        self.root.after(0, lambda: self.status_msg.set(message))
        if progress is not None:
            self.root.after(0, lambda: self.progress_bar.set(progress))

    def open_file(self, path):
        """Opens the file using the default system application."""
        try:
            if sys.platform.startswith('darwin'):
                subprocess.call(('open', path))
            elif os.name == 'nt':
                os.startfile(path)
            elif os.name == 'posix':
                subprocess.call(('xdg-open', path))
        except Exception as e:
            messagebox.showerror("Error", f"Unable to open file:\n{str(e)}")

if __name__ == "__main__":
    root = ctk.CTk()
    app = OCRApp(root)
    root.mainloop()