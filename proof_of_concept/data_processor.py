"""
Data processing module for Employee Drink Purchases Tracker.
Handles CSV loading, filtering, and data aggregation.
"""

import pandas as pd
from datetime import datetime
from typing import Optional, Dict, List, Tuple


class DataProcessor:
    """Processes Square CSV export data and filters employee purchases."""
    
    # Drink categories to filter
    DRINK_CATEGORIES = ['Beer', 'wine', 'Liqour', 'Bar Drinks', 'EMP Beer']
    
    def __init__(self):
        self.raw_data: Optional[pd.DataFrame] = None
        self.filtered_data: Optional[pd.DataFrame] = None  # Only SEMP transactions
        self.all_drinks_data: Optional[pd.DataFrame] = None  # All drink transactions
        self.employees: List[str] = []
        self.date_range: Optional[Tuple[datetime, datetime]] = None
        
    def load_csv(self, file_path: str) -> bool:
        """
        Load CSV file from Square export.
        
        Args:
            file_path: Path to the CSV file
            
        Returns:
            True if successful, False otherwise
        """
        try:
            self.raw_data = pd.read_csv(file_path)
            self._process_data()
            return True
        except Exception as e:
            print(f"Error loading CSV: {e}")
            return False
    
    def _process_data(self):
        """Process all data - both SEMP and non-SEMP transactions."""
        if self.raw_data is None:
            return
        
        # Filter for drink categories
        category_mask = self.raw_data['Category'].isin(self.DRINK_CATEGORIES)
        
        # Get ALL drink transactions (both SEMP and non-SEMP)
        self.all_drinks_data = self.raw_data[category_mask].copy()
        
        # Convert date column to datetime
        self.all_drinks_data['Date'] = pd.to_datetime(self.all_drinks_data['Date'])
        
        # Clean Net Sales column - remove $ and convert to float
        self.all_drinks_data['Net Sales'] = self.all_drinks_data['Net Sales'].replace(r'[\$,]', '', regex=True).astype(float)
        
        # Add flag for employee vs non-employee
        self.all_drinks_data['Is_Employee'] = self.all_drinks_data['Customer Name'].str.startswith('SEMP', na=False)
        
        # Filter for SEMP transactions only
        self.filtered_data = self.all_drinks_data[self.all_drinks_data['Is_Employee']].copy()
        
        # Extract employee names (remove 'SEMP ' prefix)
        self.filtered_data['Employee Name'] = self.filtered_data['Customer Name'].str.replace('SEMP ', '', regex=False)
        
        # Get unique employee list
        self.employees = sorted(self.filtered_data['Employee Name'].unique().tolist())
        
        # Get date range from all drinks data
        if not self.all_drinks_data.empty:
            self.date_range = (
                self.all_drinks_data['Date'].min(),
                self.all_drinks_data['Date'].max()
            )
    
    def get_employee_purchases(self, employee_name: str, start_date: Optional[datetime] = None, 
                              end_date: Optional[datetime] = None) -> pd.DataFrame:
        """
        Get all purchases for a specific employee.
        
        Args:
            employee_name: Name of the employee
            start_date: Optional start date filter
            end_date: Optional end date filter
            
        Returns:
            DataFrame with employee's purchases
        """
        if self.filtered_data is None:
            return pd.DataFrame()
        
        # Filter by employee
        df = self.filtered_data[self.filtered_data['Employee Name'] == employee_name].copy()
        
        # Apply date filters if provided
        if start_date:
            df = df[df['Date'] >= start_date]
        if end_date:
            df = df[df['Date'] <= end_date]
        
        # Group by drink and sum quantities and costs
        summary = df.groupby('Item').agg({
            'Qty': 'sum',
            'Net Sales': 'sum'
        }).reset_index()
        
        summary.columns = ['Drink', 'Quantity', 'Total Cost']
        summary['Total Cost'] = summary['Total Cost'].apply(lambda x: f"${x:.2f}")
        
        # Sort by total cost (convert back to float for sorting)
        summary['_cost_numeric'] = df.groupby('Item')['Net Sales'].sum().values
        summary = summary.sort_values('_cost_numeric', ascending=False)
        summary = summary.drop(columns=['_cost_numeric'])
        
        return summary
    
    def get_consolidated_drinks(self, start_date: Optional[datetime] = None, 
                                end_date: Optional[datetime] = None) -> pd.DataFrame:
        """
        Get all drinks consolidated across all employees.
        
        Args:
            start_date: Optional start date filter
            end_date: Optional end date filter
            
        Returns:
            DataFrame with consolidated drink data
        """
        if self.filtered_data is None:
            return pd.DataFrame()
        
        df = self.filtered_data.copy()
        
        # Apply date filters if provided
        if start_date:
            df = df[df['Date'] >= start_date]
        if end_date:
            df = df[df['Date'] <= end_date]
        
        # Group by drink and aggregate
        summary = df.groupby('Item').agg({
            'Qty': 'sum',
            'Net Sales': 'sum',
            'Employee Name': lambda x: ', '.join(sorted(set(x)))
        }).reset_index()
        
        summary.columns = ['Drink', 'Total Quantity', 'Total Cost', 'Employees']
        summary['Total Cost'] = summary['Total Cost'].apply(lambda x: f"${x:.2f}")
        
        # Sort by total cost (convert back to float for sorting)
        summary['_cost_numeric'] = df.groupby('Item')['Net Sales'].sum().values
        summary = summary.sort_values('_cost_numeric', ascending=False)
        summary = summary.drop(columns=['_cost_numeric'])
        
        return summary
    
    def get_drink_breakdown_by_employee(self, drink_name: str, start_date: Optional[datetime] = None,
                                       end_date: Optional[datetime] = None) -> pd.DataFrame:
        """
        Get breakdown of who purchased a specific drink.
        
        Args:
            drink_name: Name of the drink
            start_date: Optional start date filter
            end_date: Optional end date filter
            
        Returns:
            DataFrame with employee breakdown for the drink
        """
        if self.filtered_data is None:
            return pd.DataFrame()
        
        df = self.filtered_data[self.filtered_data['Item'] == drink_name].copy()
        
        # Apply date filters if provided
        if start_date:
            df = df[df['Date'] >= start_date]
        if end_date:
            df = df[df['Date'] <= end_date]
        
        # Group by employee
        summary = df.groupby('Employee Name').agg({
            'Qty': 'sum',
            'Net Sales': 'sum'
        }).reset_index()
        
        summary.columns = ['Employee', 'Quantity', 'Total Cost']
        summary['Total Cost'] = summary['Total Cost'].apply(lambda x: f"${x:.2f}")
        
        # Sort by total cost
        summary['_cost_numeric'] = df.groupby('Employee Name')['Net Sales'].sum().values
        summary = summary.sort_values('_cost_numeric', ascending=False)
        summary = summary.drop(columns=['_cost_numeric'])
        
        return summary
    
    def get_employee_vs_nonemployee_comparison(self, start_date: Optional[datetime] = None,
                                               end_date: Optional[datetime] = None) -> pd.DataFrame:
        """
        Get comparison of drink purchases by employees vs non-employees.
        
        Args:
            start_date: Optional start date filter
            end_date: Optional end date filter
            
        Returns:
            DataFrame with drinks listed alphabetically showing employee vs non-employee quantities
        """
        if self.all_drinks_data is None:
            return pd.DataFrame()
        
        df = self.all_drinks_data.copy()
        
        # Apply date filters if provided
        if start_date:
            df = df[df['Date'] >= start_date]
        if end_date:
            df = df[df['Date'] <= end_date]
        
        # Separate employee and non-employee data
        employee_df = df[df['Is_Employee']].groupby('Item')['Qty'].sum()
        nonemployee_df = df[~df['Is_Employee']].groupby('Item')['Qty'].sum()
        
        # Combine into single dataframe
        comparison = pd.DataFrame({
            'Drink': employee_df.index.union(nonemployee_df.index),
        })
        
        # Add quantities (fill 0 for drinks not purchased by one group)
        comparison['Employee Qty'] = comparison['Drink'].map(employee_df).fillna(0).astype(int)
        comparison['Non-Employee Qty'] = comparison['Drink'].map(nonemployee_df).fillna(0).astype(int)
        comparison['Total Qty'] = comparison['Employee Qty'] + comparison['Non-Employee Qty']
        
        # Calculate employee percentage (avoid division by zero)
        comparison['Employee %'] = comparison.apply(
            lambda row: f"{(row['Employee Qty'] / row['Total Qty'] * 100):.1f}%" if row['Total Qty'] > 0 else "0.0%",
            axis=1
        )
        
        # Sort alphabetically by drink name
        comparison = comparison.sort_values('Drink')
        
        return comparison
    
    def get_employee_breakdown_for_drink(self, drink_name: str, start_date: Optional[datetime] = None,
                                         end_date: Optional[datetime] = None) -> pd.DataFrame:
        """
        Get employee breakdown for a specific drink (for Sales Comparison expandable view).
        
        Args:
            drink_name: Name of the drink
            start_date: Optional start date filter
            end_date: Optional end date filter
            
        Returns:
            DataFrame with employee quantities and percentages
        """
        if self.filtered_data is None:
            return pd.DataFrame()
        
        df = self.filtered_data[self.filtered_data['Item'] == drink_name].copy()
        
        # Apply date filters if provided
        if start_date:
            df = df[df['Date'] >= start_date]
        if end_date:
            df = df[df['Date'] <= end_date]
        
        if df.empty:
            return pd.DataFrame()
        
        # Group by employee
        summary = df.groupby('Employee Name')['Qty'].sum().reset_index()
        summary.columns = ['Employee', 'Quantity']
        
        # Calculate percentage compared to other employees
        total_employee_qty = summary['Quantity'].sum()
        summary['% of Employee Purchases'] = summary.apply(
            lambda row: f"{(row['Quantity'] / total_employee_qty * 100):.1f}%" if total_employee_qty > 0 else "0.0%",
            axis=1
        )
        
        # Sort by quantity descending
        summary = summary.sort_values('Quantity', ascending=False)
        
        return summary
    
    def export_to_excel(self, data: pd.DataFrame, file_path: str, sheet_name: str = 'Report') -> bool:
        """
        Export data to Excel file.
        
        Args:
            data: DataFrame to export
            file_path: Path where to save the Excel file
            sheet_name: Name of the sheet
            
        Returns:
            True if successful, False otherwise
        """
        try:
            with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
                data.to_excel(writer, sheet_name=sheet_name, index=False)
            return True
        except Exception as e:
            print(f"Error exporting to Excel: {e}")
            return False
    
    def export_to_pdf(self, data: pd.DataFrame, file_path: str, title: str = 'Employee Drink Purchases Report') -> bool:
        """
        Export data to PDF file.
        
        Args:
            data: DataFrame to export
            file_path: Path where to save the PDF file
            title: Title for the report
            
        Returns:
            True if successful, False otherwise
        """
        try:
            from reportlab.lib import colors
            from reportlab.lib.pagesizes import letter, landscape
            from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
            from reportlab.lib.styles import getSampleStyleSheet
            from reportlab.lib.units import inch
            
            # Create PDF
            doc = SimpleDocTemplate(file_path, pagesize=landscape(letter))
            elements = []
            
            # Add title
            styles = getSampleStyleSheet()
            title_para = Paragraph(title, styles['Title'])
            elements.append(title_para)
            elements.append(Spacer(1, 0.3 * inch))
            
            # Convert DataFrame to list for table
            table_data = [data.columns.tolist()] + data.values.tolist()
            
            # Create table
            table = Table(table_data)
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            elements.append(table)
            doc.build(elements)
            return True
        except Exception as e:
            print(f"Error exporting to PDF: {e}")
            return False
