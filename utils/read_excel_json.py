from openpyxl import load_workbook
import pandas as pd
import os
import json
import numpy as np

#read all sheets from excel file and return as a dictionary
class ExcelReader:

    def excel_json(self, file_path, sheet_name=None):
        try:
            json_data = {}
            if not os.path.isfile(file_path):
                raise FileNotFoundError(f"File not found: {file_path}")
            all_sheets = pd.read_excel(file_path, sheet_name=None)
            for sheet_name, df in all_sheets.items():
                # Replace NaN values with None
                #df = df.where(pd.notnull(df), None)
                df = df.replace({np.nan: None})
                print(df)
                json_data[sheet_name] = df.to_dict(orient='records')
                
                '''df = df.where(pd.notnull(df), None)
                json_data[sheet_name] = {col: df[col].tolist() for col in df.columns}'''
            print(json.dumps(json_data, indent=4))
            return json_data
        except Exception as e:
            print(f"Error reading Excel file: {e}")
            return None
                



    def read_excel(self, file_path, sheet_name=None):
        workbook = load_workbook(filename=file_path)
        sheets = workbook.sheetnames
        data_dict = {}
        for sheet in sheets:
            if sheet_name and sheet != sheet_name:
                continue
            sheet_data = []
            current_sheet = workbook[sheet]
            print(current_sheet.cell(row=1, column=1).value)
            data_dict[sheet] = [col[0] if col else None for col in current_sheet.iter_rows(values_only=True)]
            '''for row in current_sheet.iter_rows(values_only=True):
                sheet_data.append(list(row))
            data_dict[sheet] = sheet_data'''
        return data_dict


if __name__ == "__main__":
    excel_reader = ExcelReader()
    file_name = f"src//test_data//test_data.xlsx"
    data = excel_reader.excel_json(file_name)
    print(data)