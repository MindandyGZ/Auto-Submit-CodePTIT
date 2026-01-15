import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import sys
import io

class AutoCodeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AutoCode PTIT")
        self.root.geometry("500x450")
        self.root.resizable(False, False)
        
        self.is_running = False
        self.create_widgets()
    
    def create_widgets(self):
        # Frame chính
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Tiêu đề
        title_label = ttk.Label(main_frame, text="AutoCode PTIT Bot", font=("Arial", 16, "bold"))
        title_label.pack(pady=(0, 20))
        
        # Frame đăng nhập
        login_frame = ttk.LabelFrame(main_frame, text="Thông tin đăng nhập", padding="10")
        login_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Username
        ttk.Label(login_frame, text="Tài khoản:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.username_entry = ttk.Entry(login_frame, width=40)
        self.username_entry.grid(row=0, column=1, pady=5, padx=(10, 0))
        
        # Password
        ttk.Label(login_frame, text="Mật khẩu:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.password_entry = ttk.Entry(login_frame, width=40, show="*")
        self.password_entry.grid(row=1, column=1, pady=5, padx=(10, 0))
        
        # Frame cài đặt
        settings_frame = ttk.LabelFrame(main_frame, text="Cài đặt", padding="10")
        settings_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Thời gian chờ min
        ttk.Label(settings_frame, text="Thời gian chờ tối thiểu (giây):").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.min_time_var = tk.IntVar(value=10)
        self.min_time_spin = ttk.Spinbox(settings_frame, from_=5, to=300, textvariable=self.min_time_var, width=10)
        self.min_time_spin.grid(row=0, column=1, pady=5, padx=(10, 0))
        
        # Thời gian chờ max
        ttk.Label(settings_frame, text="Thời gian chờ tối đa (giây):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.max_time_var = tk.IntVar(value=20)
        self.max_time_spin = ttk.Spinbox(settings_frame, from_=5, to=600, textvariable=self.max_time_var, width=10)
        self.max_time_spin.grid(row=1, column=1, pady=5, padx=(10, 0))
        
        # Số trang
        ttk.Label(settings_frame, text="Số trang cần duyệt:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.pages_var = tk.IntVar(value=3)
        self.pages_spin = ttk.Spinbox(settings_frame, from_=1, to=50, textvariable=self.pages_var, width=10)
        self.pages_spin.grid(row=2, column=1, pady=5, padx=(10, 0))
        
        # Folder path
        ttk.Label(settings_frame, text="Thư mục chứa bài:").grid(row=3, column=0, sticky=tk.W, pady=5)
        folder_frame = ttk.Frame(settings_frame)
        folder_frame.grid(row=3, column=1, pady=5, padx=(10, 0))
        
        self.folder_entry = ttk.Entry(folder_frame, width=25)
        self.folder_entry.pack(side=tk.LEFT)
        ttk.Button(folder_frame, text="...", width=3, command=self.browse_folder).pack(side=tk.LEFT, padx=(5, 0))
        
        # Nút điều khiển
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(pady=15)
        
        self.start_btn = ttk.Button(btn_frame, text="Bắt đầu", command=self.start_bot, width=15)
        self.start_btn.pack(side=tk.LEFT, padx=5)
        
        self.stop_btn = ttk.Button(btn_frame, text="Dừng", command=self.stop_bot, width=15, state=tk.DISABLED)
        self.stop_btn.pack(side=tk.LEFT, padx=5)
        
        # Log area
        log_frame = ttk.LabelFrame(main_frame, text="Log", padding="5")
        log_frame.pack(fill=tk.BOTH, expand=True)
        
        self.log_text = tk.Text(log_frame, height=8, state=tk.DISABLED, wrap=tk.WORD)
        scrollbar = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Load default values
        self.load_defaults()
    
    def load_defaults(self):
        self.folder_entry.insert(0, r"C_plus_plus_PTIT")
    
    def browse_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder_entry.delete(0, tk.END)
            self.folder_entry.insert(0, folder)
    
    def log(self, message):
        self.log_text.configure(state=tk.NORMAL)
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        self.log_text.configure(state=tk.DISABLED)
    
    def validate_inputs(self):
        if not self.username_entry.get().strip():
            messagebox.showerror("Lỗi", "Vui lòng nhập tài khoản!")
            return False
        if not self.password_entry.get().strip():
            messagebox.showerror("Lỗi", "Vui lòng nhập mật khẩu!")
            return False
        if self.min_time_var.get() > self.max_time_var.get():
            messagebox.showerror("Lỗi", "Thời gian tối thiểu phải nhỏ hơn thời gian tối đa!")
            return False
        return True
    
    def start_bot(self):
        if not self.validate_inputs():
            return
        
        self.is_running = True
        self.start_btn.configure(state=tk.DISABLED)
        self.stop_btn.configure(state=tk.NORMAL)
        self.log("[*] Đang khởi động bot...")
        
        # Chạy bot trong thread riêng
        thread = threading.Thread(target=self.run_bot, daemon=True)
        thread.start()
    
    def run_bot(self):
        try:
            from main_gui import startBotGUI
            startBotGUI(
                username=self.username_entry.get().strip(),
                password=self.password_entry.get().strip(),
                login_url="https://code.ptit.edu.vn/login",
                list_url="https://code.ptit.edu.vn/student/question",
                folder_path=self.folder_entry.get().strip(),
                total_pages=self.pages_var.get(),
                min_time=self.min_time_var.get(),
                max_time=self.max_time_var.get(),
                log_callback=self.log
            )
        except Exception as e:
            self.log(f"[-] Lỗi: {e}")
        finally:
            self.root.after(0, self.on_bot_finished)
    
    def on_bot_finished(self):
        self.is_running = False
        self.start_btn.configure(state=tk.NORMAL)
        self.stop_btn.configure(state=tk.DISABLED)
        self.log("[*] Bot đã dừng.")
    
    def stop_bot(self):
        self.is_running = False
        self.log("[*] Đang dừng bot...")

if __name__ == "__main__":
    root = tk.Tk()
    app = AutoCodeGUI(root)
    root.mainloop()
