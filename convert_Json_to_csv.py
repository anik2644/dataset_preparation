import json
import csv

def json_to_csv(json_file_path, csv_file_path):
    """
    Convert a JSON file containing a list of dictionaries to a CSV file
    with three columns: No., Question, Answer
    
    Args:
        json_file_path (str): Path to the input JSON file
        csv_file_path (str): Path to the output CSV file
    """
    try:
        # Read the JSON file
        with open(json_file_path, 'r', encoding='utf-8') as json_file:
            data = json.load(json_file)
        
        # Check if data is a list
        if not isinstance(data, list):
            raise ValueError("JSON data should be a list of dictionaries")
        
        # Write to CSV file with three columns
        with open(csv_file_path, 'w', newline='', encoding='utf-8') as csv_file:
            # Define the column headers
            fieldnames = ['No.', 'Question', 'Answer']
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            
            # Write header
            writer.writeheader()
            
            # Write rows with numbered Q&A pairs
            for i, item in enumerate(data, 1):
                if isinstance(item, dict):
                    writer.writerow({
                        'No.': i,
                        'Question': item.get('Question', ''),
                        'Answer': item.get('Answer', '')
                    })
        
        print(f"Successfully converted {json_file_path} to {csv_file_path}")
        print(f"Number of Q&A pairs processed: {len(data)}")
        
    except FileNotFoundError:
        print(f"Error: File {json_file_path} not found")
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON format in {json_file_path}")
    except Exception as e:
        print(f"Error: {str(e)}")

# Usage example
if __name__ == "__main__":
    # Convert sh.json to sh.csv
    json_to_csv('sh.json', 'sh.csv')