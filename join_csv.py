import pandas as pd
import os
import glob

def join_csv_files(directory_path, output_file):
    """
    Join all CSV files in a directory into a single CSV file based on column names
    
    Args:
        directory_path (str): Path to the directory containing CSV files
        output_file (str): Path for the output combined CSV file
    """
    try:
        # Get all CSV files in the directory
        csv_files = glob.glob(os.path.join(directory_path, "*.csv"))
        
        if not csv_files:
            print("No CSV files found in the directory")
            return
        
        print(f"Found {len(csv_files)} CSV files:")
        for file in csv_files:
            print(f"  - {os.path.basename(file)}")
        
        # Read all CSV files into a list of DataFrames
        dataframes = []
        for file in csv_files:
            try:
                df = pd.read_csv(file)
                df['source_file'] = os.path.basename(file)  # Add source file name
                dataframes.append(df)
                print(f"Successfully read: {os.path.basename(file)} - {len(df)} rows, {len(df.columns)} columns")
            except Exception as e:
                print(f"Error reading {file}: {str(e)}")
        
        if not dataframes:
            print("No valid CSV files could be read")
            return
        
        # Concatenate all DataFrames
        combined_df = pd.concat(dataframes, ignore_index=True, sort=False)
        
        # Save the combined DataFrame to a new CSV file
        combined_df.to_csv(output_file, index=False)
        
        print(f"\nSuccessfully combined all CSV files into: {output_file}")
        print(f"Total rows: {len(combined_df)}")
        print(f"Total columns: {len(combined_df.columns)}")
        print(f"Columns: {list(combined_df.columns)}")
        
    except Exception as e:
        print(f"Error: {str(e)}")

# Alternative version using standard csv module (if you don't have pandas)
def join_csv_files_standard(directory_path, output_file):
    """
    Join all CSV files using standard csv module (no pandas required)
    """
    import csv
    import glob
    
    try:
        # Get all CSV files in the directory
        csv_files = glob.glob(os.path.join(directory_path, "*.csv"))
        
        if not csv_files:
            print("No CSV files found in the directory")
            return
        
        print(f"Found {len(csv_files)} CSV files:")
        
        all_data = []
        all_headers = set()
        
        # First pass: read all files and collect headers
        for file in csv_files:
            try:
                with open(file, 'r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    headers = reader.fieldnames
                    if headers:
                        all_headers.update(headers)
                    print(f"  - {os.path.basename(file)}: {len(headers)} columns")
            except Exception as e:
                print(f"Error reading {file}: {str(e)}")
        
        # Second pass: read data with all columns
        for file in csv_files:
            try:
                with open(file, 'r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        row['source_file'] = os.path.basename(file)
                        all_data.append(row)
            except Exception as e:
                print(f"Error processing {file}: {str(e)}")
        
        if not all_data:
            print("No data found in CSV files")
            return
        
        # Write combined data to output file
        with open(output_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=list(all_headers) + ['source_file'])
            writer.writeheader()
            writer.writerows(all_data)
        
        print(f"\nSuccessfully combined all CSV files into: {output_file}")
        print(f"Total rows: {len(all_data)}")
        print(f"Total columns: {len(all_headers) + 1}")
        
    except Exception as e:
        print(f"Error: {str(e)}")

# Smart version that handles different column arrangements
def smart_join_csv_files(directory_path, output_file):
    """
    Smart join that handles files with different column orders and missing columns
    """
    try:
        # Get all CSV files in the directory
        csv_files = glob.glob(os.path.join(directory_path, "*.csv"))
        
        if not csv_files:
            print("No CSV files found in the directory")
            return
        
        print(f"Found {len(csv_files)} CSV files:")
        
        combined_data = []
        all_columns = set()
        
        for file in csv_files:
            try:
                df = pd.read_csv(file)
                print(f"  - {os.path.basename(file)}: {len(df)} rows, {len(df.columns)} columns")
                
                # Add source file column
                df['source_file'] = os.path.basename(file)
                
                # Collect all column names
                all_columns.update(df.columns)
                
                combined_data.append(df)
                
            except Exception as e:
                print(f"Error reading {file}: {str(e)}")
        
        if not combined_data:
            print("No valid CSV files could be read")
            return
        
        # Combine all DataFrames
        final_df = pd.concat(combined_data, ignore_index=True, sort=False)
        
        # Reorder columns to have source_file last
        columns = [col for col in final_df.columns if col != 'source_file'] + ['source_file']
        final_df = final_df[columns]
        
        # Save to file
        final_df.to_csv(output_file, index=False)
        
        print(f"\nSuccessfully combined all CSV files into: {output_file}")
        print(f"Total rows: {len(final_df)}")
        print(f"Total columns: {len(final_df.columns)}")
        print(f"Columns: {list(final_df.columns)}")
        
        # Show summary by source file
        print("\nSummary by source file:")
        summary = final_df['source_file'].value_counts()
        for file, count in summary.items():
            print(f"  - {file}: {count} rows")
        
    except Exception as e:
        print(f"Error: {str(e)}")

# Usage examples
if __name__ == "__main__":
    # Specify the directory containing your CSV files
    directory = "."  # Current directory, or specify path like "./csv_files"
    output_filename = "combined_data.csv"
    
    print("Choose joining method:")
    print("1. Pandas method (recommended)")
    print("2. Standard CSV method")
    print("3. Smart join with summary")
    
    choice = input("Enter your choice (1/2/3): ").strip()
    
    if choice == "1":
        join_csv_files(directory, output_filename)
    elif choice == "2":
        join_csv_files_standard(directory, output_filename)
    elif choice == "3":
        smart_join_csv_files(directory, output_filename)
    else:
        # Default to pandas method
        join_csv_files(directory, output_filename)