"""
Employee Drink Purchases Tracker - Main Application
A GUI application for tracking employee drink purchases from Square POS exports.
"""

import customtkinter as ctk
from tkinter import filedialog, messagebox, ttk
from datetime import datetime
import os
from data_processor import DataProcessor


class EmployeeDrinkTrackerApp(ctk.CTk):
    """Main application window for Employee Drink Tracker."""
    
    def __init__(self):
        super().__init__()
        
        # Configure window
        self.title("Employee Drink Purchases Tracker v0.1.2")
        self.geometry("1200x700")
        
        # Set theme to dark mode
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Initialize data processor
        self.processor = DataProcessor()
        self.current_view = "employee"  # "employee", "consolidated", or "comparison"
        self.current_data = None
        self.current_start_date = None  # Store for expandable view
        self.current_end_date = None
        
        # Create UI
        self._create_widgets()
        
    def _create_widgets(self):
        """Create all UI widgets."""
        # Header Frame
        header_frame = ctk.CTkFrame(self, height=80)
        header_frame.pack(fill="x", padx=10, pady=10)
        header_frame.pack_propagate(False)
        
        title_label = ctk.CTkLabel(
            header_frame, 
            text="Employee Drink Purchases Tracker v0.1.2",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(pady=20)
        
        # Control Panel Frame
        control_frame = ctk.CTkFrame(self)
        control_frame.pack(fill="x", padx=10, pady=5)
        
        # Import button
        self.import_btn = ctk.CTkButton(
            control_frame,
            text="Import CSV",
            command=self._import_csv,
            width=120
        )
        self.import_btn.pack(side="left", padx=5, pady=10)
        
        # View mode selector
        ctk.CTkLabel(control_frame, text="View Mode:").pack(side="left", padx=(20, 5))
        self.view_mode = ctk.CTkSegmentedButton(
            control_frame,
            values=["Employee View", "Consolidated View", "Sales Comparison"],
            command=self._change_view_mode,
            width=450
        )
        self.view_mode.set("Employee View")
        self.view_mode.pack(side="left", padx=5)
        
        # Employee selector (for employee view)
        ctk.CTkLabel(control_frame, text="Employee:").pack(side="left", padx=(20, 5))
        self.employee_dropdown = ctk.CTkComboBox(
            control_frame,
            values=["No data loaded"],
            command=self._on_employee_selected,
            width=200,
            state="disabled"
        )
        self.employee_dropdown.pack(side="left", padx=5)
        
        # Filter Frame
        filter_frame = ctk.CTkFrame(self)
        filter_frame.pack(fill="x", padx=10, pady=5)
        
        ctk.CTkLabel(filter_frame, text="Date Filter:").pack(side="left", padx=5, pady=10)
        
        # Start date
        ctk.CTkLabel(filter_frame, text="From:").pack(side="left", padx=(10, 5))
        self.start_date_dropdown = ctk.CTkComboBox(
            filter_frame, 
            values=["Select date"],
            width=120,
            state="disabled"
        )
        self.start_date_dropdown.set("Select date")
        self.start_date_dropdown.pack(side="left", padx=5)
        
        # End date
        ctk.CTkLabel(filter_frame, text="To:").pack(side="left", padx=(10, 5))
        self.end_date_dropdown = ctk.CTkComboBox(
            filter_frame, 
            values=["Select date"],
            width=120,
            state="disabled"
        )
        self.end_date_dropdown.set("Select date")
        self.end_date_dropdown.pack(side="left", padx=5)
        
        # Apply filter button
        self.apply_filter_btn = ctk.CTkButton(
            filter_frame,
            text="Apply Filter",
            command=self._apply_filter,
            width=100,
            state="disabled"
        )
        self.apply_filter_btn.pack(side="left", padx=10)
        
        # Clear filter button
        self.clear_filter_btn = ctk.CTkButton(
            filter_frame,
            text="Clear",
            command=self._clear_filter,
            width=80,
            state="disabled"
        )
        self.clear_filter_btn.pack(side="left", padx=5)
        
        # Export buttons
        export_frame = ctk.CTkFrame(self)
        export_frame.pack(fill="x", padx=10, pady=5)
        
        ctk.CTkLabel(export_frame, text="Export:").pack(side="left", padx=5, pady=10)
        
        self.export_excel_btn = ctk.CTkButton(
            export_frame,
            text="Export to Excel",
            command=self._export_excel,
            width=120,
            state="disabled"
        )
        self.export_excel_btn.pack(side="left", padx=5)
        
        self.export_pdf_btn = ctk.CTkButton(
            export_frame,
            text="Export to PDF",
            command=self._export_pdf,
            width=120,
            state="disabled"
        )
        self.export_pdf_btn.pack(side="left", padx=5)
        
        # Info label
        self.info_label = ctk.CTkLabel(
            export_frame,
            text="No data loaded",
            text_color="gray"
        )
        self.info_label.pack(side="right", padx=10)
        
        # Data display frame
        data_frame = ctk.CTkFrame(self)
        data_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Scrollable text widget for displaying data (Employee and Consolidated views)
        self.data_display = ctk.CTkTextbox(data_frame, font=ctk.CTkFont(family="Courier", size=11))
        self.data_display.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Treeview for Sales Comparison (initially hidden)
        self.tree_frame = ctk.CTkFrame(data_frame)
        self.tree_scrollbar = ctk.CTkScrollbar(self.tree_frame)
        self.tree_scrollbar.pack(side="right", fill="y")
        
        # Configure Treeview style for dark mode
        style = ttk.Style()
        style.theme_use('default')
        style.configure("Treeview",
                       background="#2b2b2b",
                       foreground="white",
                       rowheight=25,
                       fieldbackground="#2b2b2b",
                       borderwidth=0)
        style.map('Treeview', background=[('selected', '#1f538d')])
        style.configure("Treeview.Heading",
                       background="#1f538d",
                       foreground="white",
                       relief="flat",
                       borderwidth=1)
        style.map("Treeview.Heading",
                 background=[('active', '#2563eb')])
        
        # Create Treeview
        columns = ('Employee Qty', 'Non-Employee Qty', 'Total Qty', 'Employee %')
        self.comparison_tree = ttk.Treeview(
            self.tree_frame,
            columns=columns,
            show='tree headings',
            yscrollcommand=self.tree_scrollbar.set
        )
        self.tree_scrollbar.configure(command=self.comparison_tree.yview)
        
        # Configure columns
        self.comparison_tree.heading('#0', text='Drink', anchor='w')
        self.comparison_tree.column('#0', width=300, minwidth=200)
        
        for col in columns:
            self.comparison_tree.heading(col, text=col, anchor='center')
            self.comparison_tree.column(col, width=120, anchor='center')
        
        self.comparison_tree.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Bind click event for expandable rows
        self.comparison_tree.bind('<<TreeviewOpen>>', self._on_tree_expand)
        
    def _import_csv(self):
        """Import CSV file."""
        file_path = filedialog.askopenfilename(
            title="Select Square CSV Export",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if not file_path:
            return
        
        success = self.processor.load_csv(file_path)
        
        if success and self.processor.filtered_data is not None and not self.processor.filtered_data.empty:
            # Update employee dropdown with "All Employees" option at the top
            employee_options = ["All Employees"] + self.processor.employees
            self.employee_dropdown.configure(values=employee_options, state="normal")
            self.employee_dropdown.set("All Employees")
            
            # Populate date dropdowns with available dates
            available_dates = sorted(self.processor.filtered_data['Date'].dt.strftime('%Y-%m-%d').unique())
            self.start_date_dropdown.configure(values=available_dates, state="normal")
            self.end_date_dropdown.configure(values=available_dates, state="normal")
            
            # Set default date range to min and max
            if available_dates:
                self.start_date_dropdown.set(available_dates[0])
                self.end_date_dropdown.set(available_dates[-1])
            
            # Enable buttons
            self.apply_filter_btn.configure(state="normal")
            self.clear_filter_btn.configure(state="normal")
            self.export_excel_btn.configure(state="normal")
            self.export_pdf_btn.configure(state="normal")
            
            # Update info
            num_transactions = len(self.processor.filtered_data)
            num_employees = len(self.processor.employees)
            date_range_str = f"{available_dates[0]} to {available_dates[-1]}" if available_dates else "N/A"
            self.info_label.configure(
                text=f"Loaded: {num_transactions} transactions | {num_employees} employees | Dates: {date_range_str}",
                text_color="green"
            )
            
            # Display default view
            self._refresh_display()
            
            messagebox.showinfo("Success", f"Loaded {num_transactions} employee drink transactions!")
        else:
            messagebox.showwarning(
                "No Data", 
                "No SEMP employee drink transactions found in this file.\n\n"
                "Make sure the CSV contains transactions with 'SEMP' prefix in Customer Name."
            )
    
    def _change_view_mode(self, value):
        """Handle view mode change."""
        if value == "Employee View":
            self.current_view = "employee"
            self.employee_dropdown.configure(state="normal")
        elif value == "Sales Comparison":
            self.current_view = "comparison"
            self.employee_dropdown.configure(state="disabled")
        else:
            self.current_view = "consolidated"
            self.employee_dropdown.configure(state="disabled")
        
        self._refresh_display()
    
    def _on_employee_selected(self, choice):
        """Handle employee selection."""
        if self.current_view == "employee":
            self._refresh_display()
    
    def _apply_filter(self):
        """Apply date filter."""
        start_date_str = self.start_date_dropdown.get().strip()
        end_date_str = self.end_date_dropdown.get().strip()
        
        start_date = None
        end_date = None
        
        try:
            if start_date_str and start_date_str != "Select date":
                start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
            if end_date_str and end_date_str != "Select date":
                end_date = datetime.strptime(end_date_str, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Invalid Date", "Please select valid dates.")
            return
        
        self._refresh_display(start_date, end_date)
    
    def _clear_filter(self):
        """Clear date filter and reset to full date range."""
        if self.processor.filtered_data is not None:
            available_dates = sorted(self.processor.filtered_data['Date'].dt.strftime('%Y-%m-%d').unique())
            if available_dates:
                self.start_date_dropdown.set(available_dates[0])
                self.end_date_dropdown.set(available_dates[-1])
        self._refresh_display()
    
    def _refresh_display(self, start_date=None, end_date=None):
        """Refresh the data display."""
        if self.processor.filtered_data is None:
            return
        
        # Store dates for expandable view
        self.current_start_date = start_date
        self.current_end_date = end_date
        
        # Show/hide appropriate display widget
        if self.current_view == "comparison":
            self.data_display.pack_forget()
            self.tree_frame.pack(fill="both", expand=True, padx=5, pady=5)
        else:
            self.tree_frame.pack_forget()
            self.data_display.pack(fill="both", expand=True, padx=5, pady=5)
        
        self.data_display.delete("1.0", "end")
        
        if self.current_view == "employee":
            employee = self.employee_dropdown.get()
            if employee and employee != "No data loaded":
                # Check if "All Employees" is selected
                if employee == "All Employees":
                    # Loop through all employees
                    all_employees_data = []
                    for emp_name in self.processor.employees:
                        data = self.processor.get_employee_purchases(emp_name, start_date, end_date)
                        
                        if not data.empty:
                            # Display employee section
                            title = f"\n{'=' * 80}\n"
                            title += f"  EMPLOYEE: {emp_name}\n"
                            title += f"{'=' * 80}\n\n"
                            self.data_display.insert("end", title)
                            
                            # Format as table
                            self._display_table(data)
                            
                            # Add summary for this employee
                            total_qty = data['Quantity'].sum()
                            total_cost = data['Total Cost'].str.replace('$', '').str.replace(',', '').astype(float).sum()
                            summary = f"\n{'=' * 80}\n"
                            summary += f"  TOTAL ITEMS: {int(total_qty)} | TOTAL COST: ${total_cost:.2f}\n"
                            summary += f"{'=' * 80}\n"
                            self.data_display.insert("end", summary)
                            
                            # Collect data for export
                            all_employees_data.append(data)
                    
                    # Set combined data for export
                    if all_employees_data:
                        import pandas as pd
                        self.current_data = pd.concat(all_employees_data, ignore_index=True)
                    else:
                        self.current_data = pd.DataFrame()
                        self.data_display.insert("end", "\nNo purchases found for any employee in the selected date range.\n")
                else:
                    # Single employee view
                    data = self.processor.get_employee_purchases(employee, start_date, end_date)
                    self.current_data = data
                    
                    if not data.empty:
                        title = f"\n{'=' * 80}\n"
                        title += f"  EMPLOYEE: {employee}\n"
                        if start_date or end_date:
                            date_range = f"  Date Range: {start_date.date() if start_date else 'Start'} to {end_date.date() if end_date else 'End'}\n"
                            title += date_range
                        title += f"{'=' * 80}\n\n"
                        self.data_display.insert("end", title)
                        
                        # Format as table
                        self._display_table(data)
                        
                        # Add summary
                        total_qty = data['Quantity'].sum()
                        total_cost = data['Total Cost'].str.replace('$', '').str.replace(',', '').astype(float).sum()
                        summary = f"\n\n{'=' * 80}\n"
                        summary += f"  TOTAL ITEMS: {int(total_qty)} | TOTAL COST: ${total_cost:.2f}\n"
                        summary += f"{'=' * 80}\n"
                        self.data_display.insert("end", summary)
                    else:
                        self.data_display.insert("end", "\nNo purchases found for this employee in the selected date range.\n")
        
        elif self.current_view == "comparison":  # sales comparison view with Treeview
            data = self.processor.get_employee_vs_nonemployee_comparison(start_date, end_date)
            self.current_data = data
            
            # Clear existing tree items
            for item in self.comparison_tree.get_children():
                self.comparison_tree.delete(item)
            
            if not data.empty:
                # Populate Treeview with drink data
                for _, row in data.iterrows():
                    drink_name = row['Drink']
                    emp_qty = int(row['Employee Qty'])
                    nonemp_qty = int(row['Non-Employee Qty'])
                    total_qty = int(row['Total Qty'])
                    emp_pct = row['Employee %']
                    
                    # Insert parent row (drink) - only add dummy child if there are employee purchases
                    if emp_qty > 0:
                        item_id = self.comparison_tree.insert(
                            '',
                            'end',
                            text=drink_name,
                            values=(emp_qty, nonemp_qty, total_qty, emp_pct),
                            tags=('parent',)
                        )
                        # Add dummy child to show expand icon
                        self.comparison_tree.insert(item_id, 'end', text='Loading...', tags=('dummy',))
                    else:
                        # No employees purchased this drink, no expandable option
                        self.comparison_tree.insert(
                            '',
                            'end',
                            text=drink_name,
                            values=(emp_qty, nonemp_qty, total_qty, emp_pct),
                            tags=('parent',)
                        )
        
        else:  # consolidated view
            data = self.processor.get_consolidated_drinks(start_date, end_date)
            self.current_data = data
            
            if not data.empty:
                title = f"\n{'=' * 80}\n"
                title += f"  CONSOLIDATED DRINK PURCHASES - ALL EMPLOYEES\n"
                if start_date or end_date:
                    date_range = f"  Date Range: {start_date.date() if start_date else 'Start'} to {end_date.date() if end_date else 'End'}\n"
                    title += date_range
                title += f"{'=' * 80}\n\n"
                self.data_display.insert("end", title)
                
                # Format as table
                self._display_table(data)
                
                # Add summary
                total_qty = data['Total Quantity'].sum()
                total_cost = data['Total Cost'].str.replace('$', '').str.replace(',', '').astype(float).sum()
                summary = f"\n\n{'=' * 80}\n"
                summary += f"  TOTAL ITEMS: {int(total_qty)} | TOTAL COST: ${total_cost:.2f}\n"
                summary += f"{'=' * 80}\n"
                self.data_display.insert("end", summary)
            else:
                self.data_display.insert("end", "\nNo purchases found in the selected date range.\n")
    
    def _on_tree_expand(self, event):
        """Handle expansion of drink row to show employee details."""
        item_id = self.comparison_tree.focus()
        if not item_id:
            return
        
        # Get the drink name
        drink_name = self.comparison_tree.item(item_id, 'text')
        
        # Check if children are dummy (need to load actual data)
        children = self.comparison_tree.get_children(item_id)
        if children and self.comparison_tree.item(children[0], 'tags')[0] == 'dummy':
            # Remove dummy
            for child in children:
                self.comparison_tree.delete(child)
            
            # Get employee breakdown for this drink
            employee_data = self.processor.get_employee_breakdown_for_drink(
                drink_name,
                self.current_start_date,
                self.current_end_date
            )
            
            if not employee_data.empty:
                # Add employee rows as children
                for _, emp_row in employee_data.iterrows():
                    emp_name = emp_row['Employee']
                    emp_qty = int(emp_row['Quantity'])
                    emp_pct = emp_row['% of Employee Purchases']
                    
                    # Insert with indentation indicator
                    self.comparison_tree.insert(
                        item_id,
                        'end',
                        text=f"  → {emp_name}",
                        values=(emp_qty, '', '', emp_pct),
                        tags=('child',)
                    )
    
    def _display_table(self, data):
        """Display DataFrame as formatted table."""
        if data.empty:
            return
        
        # Get column widths
        col_widths = {}
        for col in data.columns:
            max_width = max(
                len(str(col)),
                data[col].astype(str).str.len().max()
            )
            col_widths[col] = min(max_width + 2, 50)  # Cap at 50 characters
        
        # Header
        header = "  "
        for col in data.columns:
            header += f"{col:<{col_widths[col]}}"
        header += "\n"
        
        separator = "  " + "-" * (sum(col_widths.values())) + "\n"
        
        self.data_display.insert("end", header)
        self.data_display.insert("end", separator)
        
        # Rows
        for _, row in data.iterrows():
            row_str = "  "
            for col in data.columns:
                value = str(row[col])
                if len(value) > col_widths[col] - 2:
                    value = value[:col_widths[col]-5] + "..."
                row_str += f"{value:<{col_widths[col]}}"
            row_str += "\n"
            self.data_display.insert("end", row_str)
    
    def _export_excel(self):
        """Export current view to Excel."""
        if self.current_data is None or self.current_data.empty:
            messagebox.showwarning("No Data", "No data to export.")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Save Excel File",
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")]
        )
        
        if not file_path:
            return
        
        success = self.processor.export_to_excel(self.current_data, file_path)
        
        if success:
            messagebox.showinfo("Success", f"Data exported to:\n{file_path}")
        else:
            messagebox.showerror("Error", "Failed to export to Excel.")
    
    def _export_pdf(self):
        """Export current view to PDF."""
        if self.current_data is None or self.current_data.empty:
            messagebox.showwarning("No Data", "No data to export.")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Save PDF File",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        
        if not file_path:
            return
        
        # Determine title based on view
        if self.current_view == "employee":
            employee = self.employee_dropdown.get()
            title = f"Employee Drink Purchases Report - {employee}"
        else:
            title = "Consolidated Drink Purchases Report - All Employees"
        
        success = self.processor.export_to_pdf(self.current_data, file_path, title)
        
        if success:
            messagebox.showinfo("Success", f"Data exported to:\n{file_path}")
        else:
            messagebox.showerror("Error", "Failed to export to PDF.")


def main():
    """Main entry point."""
    app = EmployeeDrinkTrackerApp()
    app.mainloop()


if __name__ == "__main__":
    main()
