import os
import sys
import shutil
import winreg
import tkinter as tk
from tkinter import filedialog, messagebox
import customtkinter as ctk
from PIL import Image
import time
import threading

# Configure CustomTkinter
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

def get_base_path():
    """Get absolute path to resource, works for dev and for PyInstaller"""
    if getattr(sys, 'frozen', False):
        # When bundled by PyInstaller, sys._MEIPASS holds the path to the bundled files
        return sys._MEIPASS
    return os.path.dirname(os.path.abspath(__file__))

class ThemeInstallerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("AsanCraft Group Theme Installer")
        self.geometry("550x420")
        self.resizable(False, False)

        base_path = get_base_path()
        self.theme_source_folder = os.path.join(base_path, "AsanCraft Group Theme")
        self.logo_path = os.path.join(base_path, "logos.png")
        self.icon_path = os.path.join(base_path, "icon.ico")
        
        # Set window and taskbar icon
        try:
            self.iconbitmap(self.icon_path)
        except Exception as e:
            print(f"Failed to set window icon: {e}")
        
        reg_path = self.get_mta_path_from_registry()
        if reg_path:
            self.default_mta_path = reg_path
        else:
            self.default_mta_path = r"C:\Program Files (x86)\MTA San Andreas 1.5"

        self.setup_ui()

    def get_mta_path_from_registry(self):
        """Find MTA San Andreas installation path from Windows Registry"""
        # First, check direct MTA registry paths for 1.6 and 1.5
        direct_mta_keys = [
            (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Multi Theft Auto: San Andreas All\1.6"),
            (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Multi Theft Auto: San Andreas All\1.5"),
            (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Multi Theft Auto: San Andreas All\1.6"),
            (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Multi Theft Auto: San Andreas All\1.5"),
        ]

        for hkey, reg_path in direct_mta_keys:
            try:
                with winreg.OpenKey(hkey, reg_path) as key:
                    # Try common value names where the path might be stored
                    for val_name in ["Last Install Location", "InstallLocation", "Path", "LastInstallDir", ""]:
                        try:
                            install_path, _ = winreg.QueryValueEx(key, val_name)
                            if install_path and os.path.exists(install_path):
                                return install_path
                        except OSError:
                            continue
            except OSError:
                continue

        # Fallback to checking Uninstall keys
        keys_to_check = [
            (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"),
            (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"),
            (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Uninstall")
        ]
        
        for hkey, reg_path in keys_to_check:
            try:
                with winreg.OpenKey(hkey, reg_path) as key:
                    for i in range(winreg.QueryInfoKey(key)[0]):
                        try:
                            sub_key_name = winreg.EnumKey(key, i)
                            if "Multi Theft Auto" in sub_key_name or "MTA San Andreas" in sub_key_name:
                                with winreg.OpenKey(key, sub_key_name) as sub_key:
                                    try:
                                        install_path, _ = winreg.QueryValueEx(sub_key, "InstallLocation")
                                        if install_path and os.path.exists(install_path):
                                            return install_path
                                    except OSError:
                                        pass
                        except OSError:
                            continue
            except OSError:
                continue
                
        return None

    def setup_ui(self):
        # Header / Logo
        try:
            img = Image.open(self.logo_path)
            self.logo_image = ctk.CTkImage(light_image=img, dark_image=img, size=(490, 150))
            logo_label = ctk.CTkLabel(self, image=self.logo_image, text="")
            logo_label.pack(pady=(20, 10))
        except Exception as e:
            print(f"Failed to load logo: {e}")
            logo_label = ctk.CTkLabel(self, text="AsanCraft Group", font=ctk.CTkFont(size=24, weight="bold"))
            logo_label.pack(pady=20)

        # Path Selection
        path_frame = ctk.CTkFrame(self, fg_color="transparent")
        path_frame.pack(pady=10, fill="x", padx=30)

        ctk.CTkLabel(path_frame, text="MTA Directory:").pack(side="left", padx=(0, 10))
        
        self.path_var = ctk.StringVar(value=self.default_mta_path)
        self.path_var.trace_add("write", self.validate_path_live)
        
        self.path_entry = ctk.CTkEntry(path_frame, textvariable=self.path_var, width=280)
        self.path_entry.pack(side="left", padx=(0, 10))

        browse_btn = ctk.CTkButton(path_frame, text="Browse", width=80, command=self.browse_path)
        browse_btn.pack(side="left")

        # Path validation label
        self.validation_label = ctk.CTkLabel(self, text="", font=ctk.CTkFont(size=11))
        self.validation_label.pack(pady=(0, 5))
        self.validate_path_live()

        # Progress Bar
        self.progress_bar = ctk.CTkProgressBar(self, width=400)
        self.progress_bar.set(0)
        self.progress_bar.pack(pady=(25, 10))

        self.status_label = ctk.CTkLabel(self, text="Ready to install...", font=ctk.CTkFont(size=12))
        self.status_label.pack(pady=5)

        # Install Button
        self.install_btn = ctk.CTkButton(self, text="Install Theme", font=ctk.CTkFont(size=16, weight="bold"),
                                         command=self.start_install, width=200, height=45)
        self.install_btn.pack(pady=20)

    def validate_path_live(self, *args):
        path = self.path_var.get()
        if not path or not os.path.exists(path):
            self.validation_label.configure(text="❌ Invalid directory path", text_color="#e74c3c")
            if hasattr(self, 'install_btn'):
                self.install_btn.configure(state="disabled")
            return
            
        is_valid, version = self.check_compatibility(path)
        if is_valid:
            self.validation_label.configure(text=f"✅ Valid MTA Directory (Version: {version})", text_color="#2ecc71")
            if hasattr(self, 'install_btn'):
                self.install_btn.configure(state="normal")
        else:
            self.validation_label.configure(text="⚠️ Path does not look like an MTA directory", text_color="#f1c40f")
            if hasattr(self, 'install_btn'):
                self.install_btn.configure(state="normal") # Still allow clicking to show the warning prompt

    def browse_path(self):
        folder_selected = filedialog.askdirectory(initialdir=self.default_mta_path)
        if folder_selected:
            self.path_var.set(folder_selected)

    def check_compatibility(self, path):
        # Look for typical MTA executables
        executables = ["Multi Theft Auto.exe", "mta_sa.exe", "MTA San Andreas.exe", "gta_sa.exe"]
        is_valid = False
        version = "Unknown"
        
        for exe in executables:
            if os.path.exists(os.path.join(path, exe)):
                is_valid = True
                break
                
        if is_valid:
            # Try to guess version from path or just return compatible
            if "1.6" in path:
                version = "1.6.x"
            elif "1.5" in path:
                version = "1.5.x"
            elif "1.4" in path:
                version = "1.4.x"
            else:
                version = "Supported Version"
                
        return is_valid, version

    def start_install(self):
        if not os.path.exists(self.theme_source_folder):
            messagebox.showerror("Error", "Theme source folder 'AsanCraft Group Theme' not found!")
            return

        mta_path = self.path_var.get()
        if not os.path.exists(mta_path):
            messagebox.showerror("Error", "MTA directory not found!")
            return

        # Check MTA version compatibility
        is_compatible, mta_version = self.check_compatibility(mta_path)
        if not is_compatible:
            proceed = messagebox.askyesno(
                "Compatibility Warning", 
                "The selected folder doesn't look like a standard MTA San Andreas directory.\nDo you want to continue anyway?"
            )
            if not proceed:
                return
        else:
            print(f"Detected MTA Version: {mta_version}")

        skins_path = os.path.join(mta_path, "skins", "AsanCraft Group Theme")
        cgui_images_path = os.path.join(mta_path, "MTA", "cgui", "images")
        
        self.install_btn.configure(state="disabled")
        self.progress_bar.set(0)
        self.status_label.configure(text="Preparing to copy files...")

        # Run installation in a separate thread to keep GUI responsive
        threading.Thread(target=self.install_process, args=(skins_path, cgui_images_path), daemon=True).start()

    def install_process(self, skins_dest, cgui_dest):
        try:
            # Count total files for progress calculation (multiply by 2 since we might copy to 2 locations depending on structure)
            total_files = sum([len(files) for r, d, files in os.walk(self.theme_source_folder)])
            copied_files = 0

            if total_files == 0:
                self.after(0, self.error_install, "No files found in theme folder to install.")
                return

            if not os.path.exists(skins_dest):
                os.makedirs(skins_dest)
            if not os.path.exists(cgui_dest):
                os.makedirs(cgui_dest)

            for root, dirs, files in os.walk(self.theme_source_folder):
                rel_path = os.path.relpath(root, self.theme_source_folder)
                
                # Check if we are inside the 'cgui/images' folder in our theme source
                is_cgui = "cgui" in rel_path.split(os.sep) or "images" in rel_path.split(os.sep)
                
                # Determine destinations based on the folder structure
                if is_cgui:
                    # Strip 'cgui\images' from rel_path if present to correctly map inside MTA\cgui\images
                    cgui_rel_path = rel_path.replace("cgui\\images", "").replace("cgui/images", "").replace("cgui", "").replace("images", "").strip(os.sep)
                    target_dirs = [os.path.join(cgui_dest, cgui_rel_path)]
                else:
                    target_dirs = [os.path.join(skins_dest, rel_path)]

                for t_dir in target_dirs:
                    if not os.path.exists(t_dir):
                        os.makedirs(t_dir)

                for file in files:
                    src_file = os.path.join(root, file)
                    
                    for t_dir in target_dirs:
                        dst_file = os.path.join(t_dir, file)
                        shutil.copy2(src_file, dst_file)
                    
                    copied_files += 1
                    
                    # Update progress
                    progress = copied_files / total_files
                    percent = int(progress * 100)
                    self.after(0, self.update_progress, progress, f"Copying ({percent}%): {file}")
                    time.sleep(0.01) # Small delay to show progress bar animation

            # Create Desktop Shortcut
            self.after(0, self.update_progress, 1.0, "Creating desktop shortcut...")
            self.create_shortcut(self.path_var.get())

            # Step 5: Registering installation details in System Registry
            self.write_registry_keys(skins_dest)

            self.after(0, self.finish_install)

        except Exception as e:
            self.after(0, self.error_install, str(e))

    def write_registry_keys(self, install_path):
        try:
            key_path = r"Software\AsanCraftTheme"
            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key_path) as key:
                winreg.SetValueEx(key, "InstallPath", 0, winreg.REG_SZ, install_path)
                winreg.SetValueEx(key, "InstallDate", 0, winreg.REG_SZ, time.strftime("%Y-%m-%d %H:%M:%S"))
                winreg.SetValueEx(key, "Version", 0, winreg.REG_SZ, "1.0")
            print("Registry keys written to HKCU\\Software\\AsanCraftTheme")
        except Exception as e:
            print(f"Failed to write registry keys: {e}")

    def create_shortcut(self, mta_path):
        import subprocess
        
        desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
        shortcut_path = os.path.join(desktop, "MTA - AsanCraftGroup.lnk")
        target_path = os.path.join(mta_path, "Multi Theft Auto.exe")
        icon_path = os.path.join(get_base_path(), "icon.ico")
        
        ps_script = f'''
$WshShell = New-Object -comObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut("{shortcut_path}")
$Shortcut.TargetPath = "{target_path}"
$Shortcut.WorkingDirectory = "{mta_path}"
$Shortcut.Description = "اجرای MTA San Andreas با تم آسان کرافت"
'''
        if os.path.exists(icon_path):
            ps_script += f'\n$Shortcut.IconLocation = "{icon_path}"'
            
        ps_script += '\n$Shortcut.Save()'
        
        try:
            # CREATE_NO_WINDOW = 0x08000000 to hide powershell popup
            subprocess.run(["powershell", "-NoProfile", "-Command", ps_script], 
                           creationflags=0x08000000, check=True)
        except Exception as e:
            print(f"Failed to create shortcut: {e}")

    def update_progress(self, value, text):
        self.progress_bar.set(value)
        self.status_label.configure(text=text)

    def finish_install(self):
        self.progress_bar.set(1)
        self.status_label.configure(text="Installation Complete!", text_color="#2ecc71")
        self.install_btn.configure(state="normal", text="Finish", command=self.quit)
        messagebox.showinfo("Success", "AsanCraft Group Theme installed successfully in MTA!")

    def error_install(self, error_msg):
        self.status_label.configure(text="Installation Failed!", text_color="#e74c3c")
        self.install_btn.configure(state="normal")
        messagebox.showerror("Error", f"An error occurred:\n{error_msg}")

if __name__ == "__main__":
    app = ThemeInstallerApp()
    app.mainloop()
