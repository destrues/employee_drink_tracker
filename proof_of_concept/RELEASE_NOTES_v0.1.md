# Release Notes - Version 0.1.0

**Employee Drink Tracker v0.1.0**  
**Release Date**: December 11, 2025  
**Build**: EmployeeDrinkTracker.exe (42.88 MB)

---

## 🎉 What's New in v0.1

### 🌙 Dark Mode Theme
- Modern dark UI for comfortable viewing
- Improved contrast and readability
- Professional appearance

### 📊 Sales Comparison View (NEW!)
Analyze employee vs non-employee purchasing patterns:
- **Alphabetical drink list** for easy scanning
- **Employee Qty** - Drinks purchased by employees (SEMP)
- **Non-Employee Qty** - Drinks purchased by regular customers
- **Total Qty** - Combined totals
- **Employee %** - Percentage of each drink purchased by employees
- **Summary totals** showing grand totals for each category

**Use Case**: Quickly identify which drinks are popular with employees vs customers

### 👥 All Employees View (NEW!)
- New **"All Employees"** option in dropdown (default)
- View all employees' purchases in one scrollable list
- Each employee gets their own section with:
  - Employee name header
  - Drink purchases table
  - Individual totals
- Perfect for reviewing all employee activity at once
- Export combines all employees' data

### Enhanced Features
- All drink data now loaded (not just SEMP transactions)
- Improved data processing for comparison analytics
- Better export support for all view modes

---

## 🎯 Complete Feature List

### Three View Modes
1. **Employee View** - Individual or all employees
2. **Consolidated View** - Employee drink aggregation with costs
3. **Sales Comparison** - Employee vs non-employee analysis

### Core Features
- ✅ Import Square POS CSV exports
- ✅ Auto-filter SEMP employee transactions
- ✅ Date filtering with dropdown selectors
- ✅ Export to Excel (.xlsx)
- ✅ Export to PDF (professional reports)
- ✅ Dark mode theme
- ✅ Real-time data display

### Data Processing
- Filters drink categories: Beer, wine, Liqour, Bar Drinks, EMP Beer
- Extracts employee names (removes "SEMP " prefix)
- Tracks both employee and non-employee purchases
- Calculates percentages and totals automatically

---

## 📦 Distribution

### What's Included
```
dist/
├── EmployeeDrinkTracker.exe              (42.88 MB)
├── Employee_Drink_Tracker_User_Guide.pdf (13.7 KB)
└── README.txt                             (1.6 KB)
```

### System Requirements
- **OS**: Windows 10 or Windows 11 (64-bit)
- **Installation**: None required
- **Python**: Not required (standalone executable)
- **Data**: Square POS CSV export files

---

## 🚀 Getting Started

1. **Launch**: Double-click `EmployeeDrinkTracker.exe`
2. **Import**: Click "Import CSV" and select your Square export
3. **Explore**: Try the three view modes
4. **Filter**: Use date filters to narrow results
5. **Export**: Save reports in Excel or PDF format

---

## 📋 Version Comparison

### v0.1.0 (Current)
- ✅ Dark mode UI
- ✅ Sales Comparison view
- ✅ All Employees option
- ✅ Employee % column
- ✅ Three view modes
- ✅ Full analytics suite

### Initial Concept (POC)
- Light mode UI
- Employee view only
- Individual employee selection
- Two view modes
- Basic functionality

---

## 🔧 Technical Details

### Built With
- **Language**: Python 3.14
- **GUI Framework**: CustomTkinter 5.2.2
- **Data Processing**: Pandas 2.3.3
- **Excel Export**: openpyxl 3.1.5
- **PDF Export**: ReportLab 4.4.6
- **Packaging**: PyInstaller 6.17.0

### Performance
- Fast CSV import (handles large files)
- Instant view switching
- Quick export generation
- Responsive UI

---

## 📊 Use Cases

### For Managers
- Track employee drink purchases
- Compare employee vs customer preferences
- Identify purchasing patterns
- Generate reports for review periods

### For Owners
- Analyze overall drink sales
- Understand employee consumption
- Plan inventory based on trends
- Monitor costs by employee

---

## 🐛 Known Issues
None reported for v0.1.0

---

## 📝 Notes

### CSV Format
Square POS export must include:
- Date, Time, Category, Item, Qty, Net Sales, Customer Name
- Employee purchases tagged with "SEMP" prefix
- Example: "SEMP John Doe"

### Data Categories
Application filters these drink categories:
- Beer
- wine
- Liqour
- Bar Drinks
- EMP Beer

### First-Time Launch
Windows may show security warning (normal for unsigned apps):
1. Click "More info"
2. Click "Run anyway"

---

## 🔮 Future Enhancements
(Potential features for future versions)
- Charts and graphs
- Custom date range picker
- Additional export formats
- Email integration
- Multi-location support

---

## 📞 Support
For issues or questions, contact your system administrator or the person who provided the application.

---

## ✅ Changelog
See `CHANGELOG.md` for detailed list of changes.

---

**Employee Drink Tracker v0.1.0**  
Built with ❤️ for efficient drink purchase tracking  
December 11, 2025
