import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image
import os
import time
import threading
from backend import StegnoBackend

# --- Premium Theme Config ---
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("green") # Neon Green Accent

class PremiumStegnoApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Setup
        self.title("HiddenPixels | CyberSec Edition")
        self.geometry("1200x800")
        self.minsize(1000, 700)
        
        # Grid: Sidebar (0) + Content (1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ================= SIDEBAR =================
        self.sidebar = ctk.CTkFrame(self, width=240, corner_radius=0, fg_color="#1e1e1e")
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(4, weight=1)

        # App Logo
        self.logo = ctk.CTkLabel(self.sidebar, text="🛡️ HiddenPixels", font=("Roboto Medium", 22))
        self.logo.grid(row=0, column=0, padx=20, pady=(40, 10))
        
        ctk.CTkLabel(self.sidebar, text="Encrypted Steganography Suite", text_color="gray60", font=("Arial", 11)).grid(row=1, column=0)

        # Menu Buttons (Styled like Tabs)
        self.btn_enc = self.create_sidebar_btn("🔒  Encryption", self.show_encrypt, 2)
        self.btn_dec = self.create_sidebar_btn("🔓  Decryption", self.show_decrypt, 3)

        # Bottom Version Info
        ctk.CTkLabel(self.sidebar, text="v4.0 Premium", text_color="#00b894", font=("Consolas", 10)).grid(row=5, column=0, pady=20)


        # ================= MAIN CONTENT AREA =================
        self.main_area = ctk.CTkFrame(self, corner_radius=0, fg_color="#2d3436") # Dark Grey
        self.main_area.grid(row=0, column=1, sticky="nsew")
        
        # We will switch between these two frames
        self.frame_encrypt = ctk.CTkFrame(self.main_area, fg_color="transparent")
        self.frame_decrypt = ctk.CTkFrame(self.main_area, fg_color="transparent")

        self.setup_encrypt_ui()
        self.setup_decrypt_ui()

        # Start App
        self.show_encrypt()

    def create_sidebar_btn(self, text, command, row):
        btn = ctk.CTkButton(self.sidebar, text=text, command=command, 
                            height=50, corner_radius=10, 
                            fg_color="transparent", text_color="white", 
                            hover_color="#00b894", anchor="w", 
                            font=("Roboto Medium", 14))
        btn.grid(row=row, column=0, padx=15, pady=10, sticky="ew")
        return btn

    # ================= UI BUILDERS =================
    
    def setup_encrypt_ui(self):
        self.frame_encrypt.pack(fill="both", expand=True, padx=40, pady=40)
        
        # Header
        ctk.CTkLabel(self.frame_encrypt, text="ENCRYPTION PROTOCOL", font=("Impact", 30), text_color="#55efc4").pack(anchor="w")
        ctk.CTkLabel(self.frame_encrypt, text="Securely embed data into image vectors using AES-256.", text_color="gray70").pack(anchor="w", pady=(0, 20))

        # --- Card Layout (Horizontal) ---
        cards_frame = ctk.CTkFrame(self.frame_encrypt, fg_color="transparent")
        cards_frame.pack(fill="both", expand=True)

        # Left Card: Input
        card_left = ctk.CTkFrame(cards_frame, fg_color="#1e1e1e", corner_radius=15, border_width=1, border_color="#55efc4")
        card_left.pack(side="left", fill="both", expand=True, padx=(0, 20))

        ctk.CTkLabel(card_left, text="1. Configuration", font=("Arial", 14, "bold"), text_color="#55efc4").pack(anchor="w", padx=20, pady=15)
        
        self.btn_sel_enc = ctk.CTkButton(card_left, text="📂 Load Source Image", command=self.select_image_enc, height=40, fg_color="#2d3436", hover_color="#00b894", border_width=1, border_color="gray")
        self.btn_sel_enc.pack(padx=20, fill="x", pady=10)

        self.entry_pass_enc = ctk.CTkEntry(card_left, placeholder_text="🔑 Set Secure Password", height=40, border_color="#2d3436")
        self.entry_pass_enc.pack(padx=20, fill="x", pady=10)

        self.txt_msg_enc = ctk.CTkTextbox(card_left, height=100, border_color="#2d3436", fg_color="#2d3436", text_color="white")
        self.txt_msg_enc.pack(padx=20, fill="x", pady=10)
        self.txt_msg_enc.insert("0.0", "Enter secret payload here...")

        # Right Card: Console & Status
        card_right = ctk.CTkFrame(cards_frame, fg_color="#1e1e1e", corner_radius=15)
        card_right.pack(side="right", fill="both", expand=True)

        ctk.CTkLabel(card_right, text="2. System Status", font=("Arial", 14, "bold"), text_color="#55efc4").pack(anchor="w", padx=20, pady=15)
        
        # Preview Image (Small)
        self.lbl_preview_enc = ctk.CTkLabel(card_right, text="[ NO SIGNAL ]", fg_color="#000000", height=150, corner_radius=10, text_color="#00b894")
        self.lbl_preview_enc.pack(padx=20, fill="x")

        # Console Log
        self.console_enc = ctk.CTkTextbox(card_right, height=100, fg_color="black", text_color="#00ff00", font=("Consolas", 12))
        self.console_enc.pack(padx=20, pady=20, fill="both", expand=True)
        self.log_msg(self.console_enc, "System Initialized. Waiting for input...")

        # Progress Bar
        self.progress_enc = ctk.CTkProgressBar(self.frame_encrypt, height=15, progress_color="#55efc4")
        self.progress_enc.set(0)
        self.progress_enc.pack(fill="x", pady=(20, 10))

        # Execute Button
        self.btn_run_enc = ctk.CTkButton(self.frame_encrypt, text="INITIATE ENCRYPTION", command=self.run_encryption, height=50, font=("Arial", 16, "bold"), fg_color="#00b894", hover_color="#00cec9", text_color="black")
        self.btn_run_enc.pack(fill="x")

        self.file_path_enc = None


    def setup_decrypt_ui(self):
        self.frame_decrypt.pack(fill="both", expand=True, padx=40, pady=40)
        
        ctk.CTkLabel(self.frame_decrypt, text="DECRYPTION PROTOCOL", font=("Impact", 30), text_color="#ff7675").pack(anchor="w")
        ctk.CTkLabel(self.frame_decrypt, text="Extract and verify encrypted data blocks.", text_color="gray70").pack(anchor="w", pady=(0, 20))

        cards_frame = ctk.CTkFrame(self.frame_decrypt, fg_color="transparent")
        cards_frame.pack(fill="both", expand=True)

        # Center Card
        card = ctk.CTkFrame(cards_frame, fg_color="#1e1e1e", corner_radius=15, border_width=1, border_color="#ff7675")
        card.pack(fill="both", expand=True)

        self.btn_sel_dec = ctk.CTkButton(card, text="📂 Load Stego-Image", command=self.select_image_dec, height=45, fg_color="#2d3436", hover_color="#ff7675")
        self.btn_sel_dec.pack(padx=40, pady=20, fill="x")

        self.entry_pass_dec = ctk.CTkEntry(card, placeholder_text="🔑 Enter Decryption Key", height=45, border_color="#2d3436")
        self.entry_pass_dec.pack(padx=40, pady=10, fill="x")

        self.console_dec = ctk.CTkTextbox(card, height=150, fg_color="black", text_color="#ff7675", font=("Consolas", 12))
        self.console_dec.pack(padx=40, pady=20, fill="both", expand=True)
        self.log_msg(self.console_dec, "Decryption Module Loaded.")

        self.btn_run_dec = ctk.CTkButton(self.frame_decrypt, text="EXTRACT DATA", command=self.run_decryption, height=50, font=("Arial", 16, "bold"), fg_color="#ff7675", hover_color="#fab1a0", text_color="black")
        self.btn_run_dec.pack(fill="x", pady=20)

        self.file_path_dec = None

    # ================= LOGIC & UTILS =================
    
    def log_msg(self, widget, msg):
        timestamp = time.strftime("%H:%M:%S")
        widget.insert("end", f"[{timestamp}] > {msg}\n")
        widget.see("end")

    def show_encrypt(self):
        self.frame_decrypt.pack_forget()
        self.frame_encrypt.pack(fill="both", expand=True, padx=40, pady=40)
        self.btn_enc.configure(fg_color="#2d3436")
        self.btn_dec.configure(fg_color="transparent")

    def show_decrypt(self):
        self.frame_encrypt.pack_forget()
        self.frame_decrypt.pack(fill="both", expand=True, padx=40, pady=40)
        self.btn_dec.configure(fg_color="#2d3436")
        self.btn_enc.configure(fg_color="transparent")

    def select_image_enc(self):
        filename = filedialog.askopenfilename(filetypes=[("Images", "*.png;*.jpg;*.jpeg")])
        if filename:
            self.file_path_enc = filename
            self.log_msg(self.console_enc, f"Image Loaded: {os.path.basename(filename)}")
            
            # Preview Logic
            try:
                img = Image.open(filename)
                img.thumbnail((250, 150))
                ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=img.size)
                self.lbl_preview_enc.configure(image=ctk_img, text="")
            except:
                pass

    def select_image_dec(self):
        filename = filedialog.askopenfilename(filetypes=[("Images", "*.png;*.jpg;*.jpeg")])
        if filename:
            self.file_path_dec = filename
            self.log_msg(self.console_dec, f"Target Loaded: {os.path.basename(filename)}")

    def run_encryption(self):
        if not self.file_path_enc: return
        msg, pwd = self.txt_msg_enc.get("0.0", "end-1c"), self.entry_pass_enc.get()
        if not msg or not pwd: return

        # Fake Loading Effect
        self.log_msg(self.console_enc, "Starting AES-256 Encryption...")
        self.progress_enc.set(0.3)
        self.update()
        time.sleep(0.5)
        
        save_path = filedialog.asksaveasfilename(defaultextension=".png")
        if save_path:
            self.log_msg(self.console_enc, "Embedding data into pixels...")
            self.progress_enc.set(0.6)
            self.update()
            
            success, res = StegnoBackend.encrypt_and_hide(self.file_path_enc, msg, pwd, save_path)
            
            self.progress_enc.set(1.0)
            if success:
                self.log_msg(self.console_enc, "SUCCESS: Encrypted Image Saved.")
                messagebox.showinfo("System", "Encryption Successful!")
            else:
                self.log_msg(self.console_enc, f"ERROR: {res}")

    def run_decryption(self):
        if not self.file_path_dec: return
        pwd = self.entry_pass_dec.get()
        
        self.log_msg(self.console_dec, "Attempting to decrypt...")
        self.update()
        time.sleep(0.5)

        success, res = StegnoBackend.decrypt_and_reveal(self.file_path_dec, pwd)
        
        if success:
            self.log_msg(self.console_dec, "ACCESS GRANTED. Message Decoded.")
            self.console_dec.insert("end", f"\n-----------------\nMESSAGE:\n{res}\n-----------------\n")
        else:
            self.log_msg(self.console_dec, f"ACCESS DENIED: {res}")

if __name__ == "__main__":
    app = PremiumStegnoApp()
    app.mainloop()