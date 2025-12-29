# Distribution Guide - Employee Drink Tracker

## 📦 Standalone Executable

The application has been compiled into a standalone Windows executable that **does not require Python** to be installed on the end-user's computer.

### Executable Details

- **File**: `EmployeeDrinkTracker.exe`
- **Location**: `dist\EmployeeDrinkTracker.exe`
- **Size**: ~43 MB
- **Platform**: Windows 10/11 (64-bit)

---

## 🚀 For End Users

### How to Run

1. **Copy the file**: Send `EmployeeDrinkTracker.exe` to the user
2. **Double-click** the `.exe` file to launch
3. **No installation needed** - runs immediately!

### First Time Running

Windows may show a security warning because the app is unsigned:
- Click **"More info"**
- Then click **"Run anyway"**

This is normal for unsigned executables. If you want to avoid this warning, you would need to code-sign the application (requires a certificate).

---

## 🔧 Rebuilding the Executable

If you need to rebuild after making changes to the code:

### Option 1: Using the Batch Script
```cmd
build_exe.bat
```

### Option 2: Manual PyInstaller Command
```cmd
python -m PyInstaller --onefile --windowed --name "EmployeeDrinkTracker" main.py
```

### Build Options Explained

- `--onefile`: Creates a single `.exe` file (easier to distribute)
- `--windowed`: No console window appears (GUI only)
- `--name "EmployeeDrinkTracker"`: Sets the executable name

---

## 📋 What to Distribute

### Minimal Distribution (Recommended)
Just send the `.exe` file:
```
EmployeeDrinkTracker.exe
```

### Complete Distribution Package
Include sample data and instructions:
```
📁 EmployeeDrinkTracker/
  ├── EmployeeDrinkTracker.exe
  ├── README_USER.txt (create simple instructions)
  └── sample-data.csv (optional example file)
```

---

## ⚠️ Important Notes

### File Size
The executable is ~43 MB because it includes:
- Python interpreter
- All required libraries (pandas, customtkinter, openpyxl, reportlab, etc.)
- Application code

### Antivirus Software
Some antivirus programs may flag PyInstaller executables as suspicious. This is a false positive. If needed:
- Whitelist the application
- Submit to antivirus vendors for analysis
- Consider code-signing (paid certificate required)

### Updates
To update the application:
1. Make changes to `main.py` or `data_processor.py`
2. Run `build_exe.bat` again
3. Distribute the new `.exe` file

---

## 🎯 Testing the Executable

Before distributing, test on a clean Windows machine:
1. Copy only the `.exe` file (no Python installed)
2. Double-click to run
3. Import a CSV file
4. Test all features (filtering, views, exports)
5. Verify Excel and PDF exports work

---

## 📂 Build Artifacts

After building, you'll see these folders:
- **`dist/`** - Contains the final `.exe` ✅ (distribute this)
- **`build/`** - Temporary build files (can delete)
- **`*.spec`** - PyInstaller configuration (can keep for rebuild)

---

## 🔒 Security Considerations

### For Business Use
If distributing to employees:
- Store `.exe` on company network drive
- Use group policy to whitelist the application
- Consider code-signing for professional deployments

### Code Signing (Optional)
To get rid of Windows security warnings:
1. Purchase a code signing certificate (~$100-400/year)
2. Sign the executable using `signtool.exe`
3. Users won't see security warnings

---

## 📞 Support

If end users encounter issues:
1. Verify they're on Windows 10/11 64-bit
2. Check antivirus hasn't quarantined the file
3. Ensure they have write permissions for exports
4. Test with the sample CSV files first

---

## ✅ Checklist Before Distribution

- [ ] Tested executable on clean machine (no Python)
- [ ] All features work (import, filter, export)
- [ ] Excel export creates valid `.xlsx` files
- [ ] PDF export creates valid `.pdf` files
- [ ] Provided user instructions
- [ ] Included sample CSV file (optional)
- [ ] Documented naming convention (SEMP prefix)
