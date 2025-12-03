import pandas as pd
from openpyxl import Workbook, load_workbook
import os

def create_excel(filename, data, sheet_name='Sheet1'):
    """
    Create a new Excel file with the given data.
    
    Args:
        filename (str): Path to the new Excel file.
        data (list of dict): Data to write (list of rows).
        sheet_name (str): Name of the sheet.
    """
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False, sheet_name=sheet_name)
    print(f"Created Excel file: {filename}")

def read_excel(filename, sheet_name=0):
    """
    Read an Excel file into a list of dictionaries.
    
    Args:
        filename (str): Path to the Excel file.
        sheet_name (str or int): Sheet name or index to read.
        
    Returns:
        list of dict: The data from the Excel file.
    """
    if not os.path.exists(filename):
        raise FileNotFoundError(f"File not found: {filename}")
    
    df = pd.read_excel(filename, sheet_name=sheet_name)
    return df.to_dict(orient='records')

def append_to_excel(filename, data, sheet_name='Sheet1'):
    """
    Append data to an existing Excel file.
    
    Args:
        filename (str): Path to the Excel file.
        data (list of dict): Data to append.
        sheet_name (str): Sheet name to append to.
    """
    if not os.path.exists(filename):
        create_excel(filename, data, sheet_name)
        return

    new_df = pd.DataFrame(data)
    
    # Load existing file to append properly without overwriting
    with pd.ExcelWriter(filename, mode='a', engine='openpyxl', if_sheet_exists='overlay') as writer:
        # Check if sheet exists, if so, find the last row
        try:
            writer.book[sheet_name]
            startrow = writer.book[sheet_name].max_row
            header = False
        except KeyError:
            startrow = 0
            header = True
            
        new_df.to_excel(writer, index=False, header=header, startrow=startrow, sheet_name=sheet_name)
    print(f"Appended to Excel file: {filename}")
