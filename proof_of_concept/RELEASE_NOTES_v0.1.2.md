# Release Notes - Version 0.1.2

**Employee Drink Tracker v0.1.2**  
**Release Date**: December 11, 2025  
**Build**: EmployeeDrinkTracker.exe (42.88 MB)

---

## 🎉 What's New in v0.1.2

### 🌳 **Interactive Treeview in Sales Comparison** (Major Enhancement!)

The Sales Comparison view has been completely upgraded with an interactive, expandable tree widget!

**Features:**
- **Click to Expand** - Click on any drink to see which employees purchased it
- **Employee Breakdown** - Shows each employee's quantity and percentage
- **Expand/Collapse** - Native `[+]` and `[-]` icons for intuitive navigation
- **Hierarchical Display** - Clear parent (drink) and child (employee) relationships
- **Lazy Loading** - Employee details load on-demand for better performance
- **Dark Mode Styled** - Matches the overall app theme perfectly

**Example:**
```
Drink                  Employee Qty  Non-Employee Qty  Total Qty  Employee %
[+] 805                4             1                 5          80.0%
[-] Bud Light          5             12                17         29.4%
  → Kelly Arciaga      2                                          40.0%
  → John Smith         3                                          60.0%
[ ] Corona Extra       0             8                 8          0.0%
```

### 🎯 **Benefits**

✅ **More Interactive** - Click to explore employee details  
✅ **Better UX** - Native tree widget with smooth interactions  
✅ **Professional Look** - Polished, modern interface  
✅ **Easy Navigation** - Expand multiple drinks at once  
✅ **Performance** - Loads employee data only when needed  

---

## 📋 Complete Feature Set (v0.1.2)

### Three View Modes
1. **Employee View** - Individual or all employees
2. **Consolidated View** - Employee drink aggregation
3. **Sales Comparison** - Interactive employee vs non-employee analysis ⭐ ENHANCED

### Core Features
- ✅ Import Square CSV exports
- ✅ Auto SEMP filtering
- ✅ Date filtering (dropdown selectors)
- ✅ Excel export (.xlsx)
- ✅ PDF export (professional)
- ✅ Dark mode UI
- ✅ Interactive Treeview ⭐ NEW

---

## 🔄 Upgrade from v0.1.0

### What Changed
- Sales Comparison now uses Treeview instead of static text
- Click to expand drinks and see employee details
- Better visual hierarchy with arrow indicators
- Improved performance with lazy loading

### Backwards Compatible
- All existing features work the same
- Employee and Consolidated views unchanged
- Data files compatible (no migration needed)

---

## 🆕 New Features Since v0.1.0

| Feature | v0.1.0 | v0.1.2 |
|---------|--------|--------|
| Sales Comparison View | ✅ Static text | ✅ Interactive Treeview |
| Employee Breakdown | ❌ | ✅ Click to expand |
| Hierarchical Display | ❌ | ✅ Parent/child rows |
| Lazy Loading | ❌ | ✅ On-demand data |

---

## 📦 Distribution

**File**: `EmployeeDrinkTracker_v0.1.2.zip` (42.5 MB)

**Contains:**
- EmployeeDrinkTracker.exe (42.88 MB)
- Employee_Drink_Tracker_User_Guide.pdf (13.7 KB)
- README.txt (1.6 KB)

---

## 🔧 Technical Changes

### New Methods
- `get_employee_breakdown_for_drink()` in data_processor.py
- `_on_tree_expand()` in main.py for handling tree expansion

### New Imports
- Added `ttk` from tkinter for Treeview widget

### UI Changes
- Treeview widget with dark mode styling
- Dynamic widget switching (textbox for Employee/Consolidated, Treeview for Comparison)
- Column configuration for optimal display
- Scrollbar integration

---

## 🚀 Getting Started

### For New Users
1. Extract `EmployeeDrinkTracker_v0.1.2.zip`
2. Double-click `EmployeeDrinkTracker.exe`
3. Import CSV and explore!

### For Existing Users (Upgrading from v0.1.0)
1. Delete old `EmployeeDrinkTracker.exe`
2. Extract new v0.1.2 files
3. Run the new executable
4. Try the new Sales Comparison view!

---

## 🎯 How to Use the New Treeview

1. **Import your CSV** as usual
2. **Switch to Sales Comparison** view
3. **Click the [+] icon** next to any drink with employee purchases
4. **View employee breakdown** - see who purchased what
5. **Click [-] to collapse** when done
6. **Expand multiple drinks** to compare across beverages

---

## 🐛 Known Issues
None reported for v0.1.2

---

## 📝 Notes

- Treeview only appears in Sales Comparison view
- Employee and Consolidated views continue to use textbox display
- Export functionality works the same across all views
- Dark mode Treeview matches app theme

---

## ✅ Version History

### v0.1.2 (Current)
- Interactive Treeview in Sales Comparison
- Expandable employee details
- Enhanced UX

### v0.1.0
- Dark mode UI
- Sales Comparison view (static)
- All Employees option
- Employee % column

---

**Employee Drink Tracker v0.1.2**  
Interactive Sales Analysis Made Easy  
December 11, 2025
