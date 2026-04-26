# MTA:SA AsanCraft Group Theme Installer
*Read this in other languages: [English](#english) | [فارسی (Persian)](#فارسی)*

---

<h2 id="english">🇬🇧 English</h2>

An automated, advanced theme and skin installer for **Multi Theft Auto: San Andreas (MTA:SA)**, specifically designed for the **AsanCraft Group**. This project includes both a command-line/PowerShell advanced installer and a user-friendly GUI installer.

### ✨ Features
* **Dual Installation Paths:** 
  * Replaces the default MTA UI images in `MTA\cgui\images`.
  * Installs the theme as a selectable skin in the `skins\AsanCraft Group Theme` directory.
* **Auto-Detection:** Automatically locates the MTA:SA installation directory (supports versions 1.5 and 1.6) via Windows Registry and default fallback paths.
* **UAC Escalation:** Automatically requests Administrator privileges if not already running as Admin.
* **Validation & Logging:** Performs post-installation file validation to ensure no files were missed and generates a detailed `install_theme.log` file.
* **Desktop Shortcut:** Creates a custom desktop shortcut to launch MTA:SA with your custom `icon.ico`.
* **GUI & CLI Options:** Choose between a detailed console output installer or a graphical WinForms-based installer.

### 📂 Directory Structure
Before running the installers, ensure your directory looks like this:
```text
📁 MTA AsanCraft Group Theme
 ├── 📁 AsanCraft_Group_Theme/   # Your theme files (CGUI.xml, cgui/images/, etc.)
 ├── 📄 install_theme.bat        # Advanced Console Installer
 ├── 📄 install_theme_gui.bat    # Graphical (GUI) Installer
 ├── 📄 icon.ico                 # Custom icon for the GUI and Desktop Shortcut
 └── 📄 README.md                # This file
```

### 🚀 How to Use
**Method 1: Advanced Installer (Recommended)**
1. Double-click `install_theme.bat`.
2. Allow the Administrator privilege request (UAC) if prompted.
3. The script will automatically find your MTA folder, install the files, validate them, and create a desktop shortcut.

**Method 2: GUI Installer**
1. Double-click `install_theme_gui.bat`.
2. A graphical window will appear with your MTA path. Click the Install button.

### ⚙️ Applying the Theme In-Game
1. Launch **MTA: San Andreas**.
2. Go to **Settings** -> **Interface**.
3. Under the **Skin** dropdown, select `AsanCraft Group Theme` and click **OK**.

---

<div dir="rtl">

<h2 id="فارسی">🇮🇷 فارسی (Persian)</h2>

یک نصب‌کننده پیشرفته، خودکار و حرفه‌ای برای تم و پوسته بازی **Multi Theft Auto: San Andreas (MTA:SA)**، که به‌طور اختصاصی برای گروه **AsanCraft (آسان کرافت)** طراحی شده است. این پروژه شامل دو نسخه نصب‌کننده است: یک نسخه پیشرفته متنی (کنسول) و یک نسخه گرافیکی (GUI) کاربرپسند.

### ✨ ویژگی‌ها
* **نصب دوگانه:** 
  * جایگزینی خودکار تصاویر پیش‌فرض رابط کاربری MTA در مسیر `MTA\cgui\images`.
  * نصب کامل تم به‌عنوان یک پوسته (Skin) قابل انتخاب در مسیر `skins\AsanCraft Group Theme`.
* **تشخیص خودکار مسیر:** پیدا کردن هوشمند مسیر نصب بازی MTA (نسخه‌های 1.5 و 1.6) از طریق خواندن رجیستری ویندوز.
* **دریافت خودکار دسترسی ادمین (UAC):** در صورت نداشتن دسترسی Administrator، اسکریپت به‌طور خودکار درخواست دسترسی می‌کند.
* **اعتبارسنجی و لاگ‌گیری دقیق:** بررسی تک‌تک فایل‌ها پس از پایان کپی برای اطمینان از نصب کامل، و ثبت تمام مراحل در فایل `install_theme.log`.
* **ساخت میان‌بر (Shortcut) اختصاصی:** ایجاد یک شورتکات روی دسکتاپ برای اجرای بازی با آیکون اختصاصی `icon.ico`.
* **دو نسخه متفاوت:** امکان استفاده از نصب‌کننده سریع متنی یا نصب‌کننده گرافیکی پنجره‌دار.

### 📂 ساختار پوشه‌ها
قبل از اجرای نصب‌کننده، مطمئن شوید فایل‌های شما به این شکل در کنار هم قرار دارند:
```text
📁 MTA AsanCraft Group Theme
 ├── 📁 AsanCraft Group Theme/   # پوشه فایل‌های تم شما (شامل CGUI.xml و عکس‌ها)
 ├── 📄 install_theme.bat        # نصب‌کننده پیشرفته (کنسول)
 ├── 📄 install_theme_gui.bat    # نصب‌کننده گرافیکی (پنجره‌دار)
 ├── 📄 icon.ico                 # آیکون اختصاصی شما برای شورتکات و برنامه
 └── 📄 README.md                # همین فایل راهنما
```

### 🚀 آموزش استفاده
**روش اول: نصب‌کننده پیشرفته (پیشنهادی)**
۱. روی فایل `install_theme.bat` دوبار کلیک کنید.
۲. در صورت باز شدن پنجره تایید ویندوز (UAC)، گزینه Yes را بزنید تا دسترسی ادمین داده شود.
۳. اسکریپت به‌طور خودکار مسیر بازی را پیدا کرده، فایل‌ها را نصب و تایید می‌کند و یک شورتکات روی دسکتاپ می‌سازد.

**روش دوم: نصب‌کننده گرافیکی**
۱. روی فایل `install_theme_gui.bat` دوبار کلیک کنید.
۲. یک پنجره گرافیکی باز می‌شود که مسیر بازی را پیدا کرده است؛ فقط کافیست روی دکمه **"نصب تم"** کلیک کنید.

### ⚙️ فعال‌سازی تم در داخل بازی
۱. بازی **MTA: San Andreas** را اجرا کنید.
۲. به بخش **Settings** (تنظیمات) و سپس تب **Interface** (رابط کاربری) بروید.
۳. از منوی کشویی **Skin**، گزینه `AsanCraft Group Theme` را انتخاب کرده و روی **OK** کلیک کنید.

### 🛠️ عیب‌یابی
اگر نصب با خطا مواجه شد:
* فایل `install_theme.log` را باز کنید تا دلیل دقیق خطا را متوجه شوید.
* مطمئن شوید بازی MTA در حال اجرا نیست (بازی را ببندید تا فایل‌ها قفل نباشند).
* بررسی کنید که پوشه `AsanCraft Group Theme` دقیقاً در کنار فایل نصاب وجود داشته باشد.

</div>
