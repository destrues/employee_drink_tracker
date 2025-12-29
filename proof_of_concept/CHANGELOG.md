# Changelog - Employee Drink Tracker

All notable changes to this project will be documented in this file.

## [0.1.2] - 2025-12-11

### Added
- **Interactive Treeview in Sales Comparison** - Replaced static text with expandable/collapsible tree widget
  - Click on drinks to expand and see employee breakdown
  - Shows employee names, quantities, and percentage of employee purchases
  - Lazy loading for better performance
  - Dark mode styled Treeview matching app theme
- New data method: `get_employee_breakdown_for_drink()` - Returns employee details for specific drinks

### Changed
- Sales Comparison view now uses ttk.Treeview instead of textbox for better interactivity
- Added arrow indicator (→) for child rows in tree hierarchy
- Improved UX with native expand/collapse icons

### Technical
- Added ttk import for Treeview widget
- Dynamic widget switching between textbox and Treeview based on view mode
- Treeview styling configured for dark mode consistency

---

## [0.1.0] - 2025-12-11

### Added
- **Dark Mode UI** - Modern dark theme for easier viewing
- **Sales Comparison View** - New view showing employee vs non-employee drink purchases
  - Displays drinks alphabetically
  - Shows Employee Qty, Non-Employee Qty, Total Qty
  - Includes Employee % column showing percentage purchased by employees
- **All Employees Option** - View all employees' purchases in sequence
  - Added "All Employees" to dropdown (default selection)
  - Displays each employee with their own section and totals
  - Export works with All Employees (combines all data)

### Changed
- Data processor now loads ALL drink transactions (not just SEMP)
- Employee dropdown now includes "All Employees" as first option
- View mode selector expanded to 3 options (Employee View, Consolidated View, Sales Comparison)

### Features
- Import Square POS CSV exports
- Filter by SEMP employee prefix
- Three view modes:
  1. Employee View (individual or all employees)
  2. Consolidated View (employee drink aggregation)
  3. Sales Comparison (employee vs non-employee analysis)
- Date filtering with dropdown selectors
- Excel export (.xlsx)
- PDF export with professional formatting
- Dark mode theme

### Technical
- Built with Python 3.14, CustomTkinter, Pandas
- Standalone Windows executable (no Python installation required)
- Size: ~43 MB (includes Python runtime and all dependencies)

---

## Initial Release Features

### Core Functionality
- CSV import from Square POS exports
- Automatic SEMP transaction filtering
- Drink category filtering (Beer, wine, Liqour, Bar Drinks, EMP Beer)
- Employee name extraction (removes "SEMP " prefix)

### Data Views
- Individual employee purchase tracking
- Consolidated employee drink view
- Sales comparison (employee vs non-employee)

### Export Options
- Excel export with formatted spreadsheets
- PDF export with professional table layout

### User Interface
- Modern dark theme
- Intuitive control layout
- Date range filtering
- Real-time data display
- Status information bar

---

**Platform**: Windows 10/11 (64-bit)  
**Build Date**: December 11, 2025  
**Executable**: EmployeeDrinkTracker.exe (42.88 MB)
