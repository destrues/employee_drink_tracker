# Employee Drink Purchases Tracker - Proof of Concept

## Project Overview

A Python GUI application designed to help restaurant owners/managers track employee drink purchases from Square POS export data. This application filters and analyzes transactions where employees use specially-designated customer accounts with the "SEMP" prefix.

## Business Problem

The restaurant owner wants to monitor what drinks employees are purchasing when they use their employee customer accounts. Each employee has a Square customer account with a naming convention of **"SEMP [EMPLOYEE NAME]"** (e.g., "SEMP Kelly Arciaga").

## Application Requirements

### Core Functionality

1. **Data Import**
   - Load Square CSV export files
   - Filter transactions to show ONLY line items where the customer name starts with "SEMP"
   - Extract drink-related purchases (Beer, Wine, Liquor, Bar Drinks categories)

2. **Data Display - Two View Modes**
   - **Individual Employee View**: Display purchases grouped by a specific employee
     - Show each drink purchased with quantity and cost
   - **Consolidated Drink View**: Display all drinks across all employees
     - Show breakdown of which employees purchased each drink
     - Include quantities and costs per employee

3. **Filtering Capabilities**
   - Date range filter based on the imported transaction dates
   - Apply filters to both view modes

4. **Sorting**
   - Sortable columns in both views
   - Default sort: by total cost (descending)
   - Allow user to change sort criteria

5. **Export Reports**
   - Export filtered/sorted data to **Excel** format
   - Export filtered/sorted data to **PDF** format
   - Reports should be clean and easy to read

### Technical Stack

- **Language**: Python
- **GUI Framework**: CustomTkinter (chosen for modern appearance while maintaining functionality)
- **Data Processing**: pandas (for CSV parsing and data manipulation)
- **Export Libraries**: 
  - openpyxl or xlsxwriter (for Excel export)
  - reportlab or fpdf (for PDF export)

## Data Structure

### Square CSV Format
The Square export contains the following key columns:
- `Date`: Transaction date
- `Time`: Transaction time
- `Category`: Item category (Beer, Wine, Liquor, Bar Drinks, etc.)
- `Item`: Specific drink name
- `Qty`: Quantity purchased
- `Net Sales`: Amount paid (after discounts)
- `Customer Name`: **Key field** - Contains "SEMP [Employee Name]" for employee purchases

### Employee Identification
- Format: `SEMP [EMPLOYEE NAME]`
- Examples:
  - SEMP Kelly Arciaga
  - SEMP Nicholas Smith
  - SEMP Megan Piscitello

## Test Data

Located in `proof_of_concept/` folder:

### Files
1. **test-mixed-data.csv** - Primary test file (40 transactions)
   - 25 SEMP employee transactions (5 employees)
   - 15 regular customer transactions (should be filtered out)
   - Date range: Dec 10-12, 2025

2. **items-2025-11-05-2025-11-11.csv** - Real Square export sample
3. **items-2025-12-07-2025-12-14.csv** - Real Square export sample

### Test Employees
1. SEMP Kelly Arciaga (6 purchases)
2. SEMP Nicholas Smith (6 purchases)
3. SEMP Megan Piscitello (3 purchases)
4. SEMP Shawna Cameron (4 purchases)
5. SEMP Jessyca Thompson (4 purchases)

## Expected User Workflow

1. **Launch Application**
2. **Import Data**: Select Square CSV export file(s)
3. **View Data**: 
   - Switch between Individual Employee view or Consolidated Drink view
   - Apply date filters as needed
   - Sort columns by clicking headers
4. **Export Report**: Choose Excel or PDF format and save

## Success Criteria

- ✅ Application correctly filters ONLY "SEMP" prefixed customer transactions
- ✅ Both view modes display accurate data
- ✅ Date filtering works correctly
- ✅ Sorting functions properly in all columns
- ✅ Excel export produces readable, formatted workbook
- ✅ PDF export produces clean, professional report
- ✅ GUI is intuitive and responsive

## Project Structure

```
emp_drink_purchases/
├── proof_of_concept/
│   ├── README.md (this file)
│   ├── test-mixed-data.csv (primary test data)
│   ├── test-semp-data.csv (SEMP-only test data)
│   ├── items-2025-11-05-2025-11-11.csv (real data sample)
│   ├── items-2025-12-07-2025-12-14.csv (real data sample)
│   └── [application files to be created]
└── Fw_ EMP excel sheet/ (original data samples)
```

## Development Notes

- Focus on functionality first, aesthetics second
- Ensure data accuracy in all filtering and calculations
- Handle edge cases (empty customer names, missing data)
- Test with both test data and real Square exports

## Future Enhancements (Out of Scope for POC)

- Multi-file import and aggregation
- Historical trend analysis
- Employee spending limits/alerts
- Database storage for historical data
- Web-based version

---

**Created**: December 11, 2025  
**Status**: Proof of Concept - Development Phase
