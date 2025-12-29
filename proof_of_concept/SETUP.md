# Setup and Usage Guide

## Prerequisites

You need Python 3.9 or later installed on your Windows machine.

### Installing Python

1. Download Python from [python.org](https://www.python.org/downloads/)
2. Run the installer
3. **IMPORTANT**: Check "Add Python to PATH" during installation
4. Verify installation by opening PowerShell and running:
   ```powershell
   python --version
   ```
   or
   ```powershell
   py --version
   ```

## Installation Steps

1. **Open PowerShell** and navigate to the project folder:
   ```powershell
   cd "D:\code\Sidelines\emp_drink_purchases\proof_of_concept"
   ```

2. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```
   
   If `pip` doesn't work, try:
   ```powershell
   python -m pip install -r requirements.txt
   ```
   or
   ```powershell
   py -m pip install -r requirements.txt
   ```

3. **Verify installation**:
   ```powershell
   pip list
   ```
   You should see:
   - customtkinter
   - pandas
   - openpyxl
   - reportlab
   - python-dateutil

## Running the Application

From the `proof_of_concept` folder, run:

```powershell
python main.py
```

or

```powershell
py main.py
```

## Using the Application

### 1. Import Data
- Click **"Import CSV"** button
- Select a Square export CSV file (e.g., `test-mixed-data.csv`)
- The application will automatically filter for SEMP employee transactions

### 2. View Modes

#### Employee View
- Select an employee from the dropdown
- See all drinks purchased by that employee
- Quantities and costs are aggregated by drink type

#### Consolidated View
- Click "Consolidated View" button
- See all drinks across all employees
- Shows which employees purchased each drink

### 3. Date Filtering

- Enter dates in **YYYY-MM-DD** format (e.g., `2025-12-10`)
- Use **From** field for start date
- Use **To** field for end date
- Click **"Apply Filter"** to filter data
- Click **"Clear"** to remove filters

### 4. Exporting Reports

- Click **"Export to Excel"** to save as .xlsx file
- Click **"Export to PDF"** to save as .pdf file
- Choose a location and filename when prompted

## Testing the Application

### Test with Sample Data

Use the provided test file: `test-mixed-data.csv`

This file contains:
- 25 SEMP employee transactions (should be imported)
- 15 regular customer transactions (should be filtered out)
- 5 different employees
- Date range: December 10-12, 2025

### Expected Results

After importing `test-mixed-data.csv`:
- You should see: **"Loaded 25 employee drink transactions!"**
- 5 employees should appear in the dropdown:
  - Jessyca Thompson
  - Kelly Arciaga
  - Megan Piscitello
  - Nicholas Smith
  - Shawna Cameron

### Test Scenarios

1. **Test Employee View**:
   - Select "Kelly Arciaga"
   - Should see 6 drinks with total quantities and costs
   - Try changing to different employees

2. **Test Consolidated View**:
   - Click "Consolidated View"
   - Should see all unique drinks across all employees
   - Employee names should be listed for each drink

3. **Test Date Filter**:
   - Enter: From `2025-12-10` To `2025-12-10`
   - Click "Apply Filter"
   - Should only show purchases from Dec 10

4. **Test Export**:
   - Export to Excel - should create formatted spreadsheet
   - Export to PDF - should create formatted report

## Troubleshooting

### "No SEMP employee drink transactions found"

- Make sure the CSV has a "Customer Name" column
- Employee customer names must start with "SEMP"
- Items must be in drink categories: Beer, wine, Liqour, Bar Drinks

### Import Error: Missing Module

If you get module not found errors:
```powershell
pip install [missing-module-name]
```

### Application Won't Start

- Verify Python installation: `python --version`
- Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`
- Check you're in the correct directory

## File Structure

```
proof_of_concept/
├── main.py                          # Main GUI application
├── data_processor.py                # Data processing logic
├── requirements.txt                 # Python dependencies
├── README.md                        # Project documentation
├── SETUP.md                         # This file
├── test-mixed-data.csv             # Primary test data
├── test-semp-data.csv              # SEMP-only test data
├── items-2025-11-05-2025-11-11.csv # Real Square export sample
└── items-2025-12-07-2025-12-14.csv # Real Square export sample
```

## Next Steps

1. Test with the provided sample data
2. Test with your own Square export files
3. Verify the filtering is working correctly
4. Test all export formats
5. If everything works, consider moving to production use

## Support

For issues or questions:
- Check that CSV format matches Square export format
- Verify employee names start with "SEMP"
- Ensure dates are in YYYY-MM-DD format
