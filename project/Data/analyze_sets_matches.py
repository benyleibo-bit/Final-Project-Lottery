#!/usr/bin/env python
"""
Script to analyze how many lottery numbers match each SET for every draw.
"""
import pandas as pd
from pathlib import Path

# Get the data directory path
DATA_PATH = Path(__file__).parent

def load_data():
    """Load both Excel files"""
    lotto_file = DATA_PATH / "Lotto Results till 03-12-2025.xlsx"
    sets_file = DATA_PATH / "SETS data.xlsx"
    
    # Load Lotto Results - skip first row which seems to be extra header
    lotto_df = pd.read_excel(lotto_file, header=1)
    
    # Load SETS data
    sets_df = pd.read_excel(sets_file)
    
    print("Lotto Results columns:", lotto_df.columns.tolist())
    print("SETS data columns:", sets_df.columns.tolist())
    print(f"\nLotto Results shape: {lotto_df.shape}")
    print(f"SETS data shape: {sets_df.shape}")
    print("\nFirst few rows of Lotto Results:")
    print(lotto_df.head())
    print("\nFirst few rows of SETS data:")
    print(sets_df.head())
    
    return lotto_df, sets_df


def get_sets_from_data(sets_df):
    """
    Parse SETS data - each row is a SET with its numbers
    Returns a dictionary: {SET_name: set_of_numbers}
    """
    sets_dict = {}
    
    for idx, row in sets_df.iterrows():
        set_name = row['SET Name']
        if pd.isna(set_name):
            continue
            
        # Get all numbers for this SET (from column 1 onwards, excluding last column)
        numbers = set()
        for col in sets_df.columns[1:-1]:  # Skip 'SET Name' and 'How many numbers in SET'
            val = row[col]
            if pd.notna(val):
                try:
                    numbers.add(int(val))
                except (ValueError, TypeError):
                    pass
        
        if numbers:
            sets_dict[set_name] = numbers
            print(f"{set_name}: {len(numbers)} numbers - {sorted(numbers)}")
    
    return sets_dict


def analyze_matches(lotto_df, sets_dict):
    """
    For each lottery draw, check how many numbers match each SET
    """
    # Find columns that contain the lottery numbers
    # Looking for columns with numbers 1-6 or similar pattern
    lotto_cols = lotto_df.columns.tolist()
    print(f"\nAll lotto columns: {lotto_cols}")
    
    # The lottery numbers should be in columns after the date
    # Let's find numeric columns that could be lottery numbers (values 1-37)
    number_columns = []
    for col in lotto_cols:
        if lotto_df[col].dtype in ['int64', 'float64']:
            col_values = lotto_df[col].dropna()
            if len(col_values) > 0:
                if col_values.min() >= 1 and col_values.max() <= 37:
                    number_columns.append(col)
    
    print(f"Potential lottery number columns: {number_columns}")
    
    # Take first 6 columns that look like lottery numbers
    # Usually they are columns index 2-7 (after Lottery No and Date)
    if len(number_columns) < 6:
        # Try getting columns by position (columns 2-7)
        number_columns = lotto_cols[2:8]
    
    print(f"Using columns for lottery numbers: {number_columns[:6]}")
    
    # Create results
    results = []
    
    for idx, lotto_row in lotto_df.iterrows():
        # Get the 6 lottery numbers for this draw
        lottery_numbers = set()
        for col in number_columns[:6]:
            val = lotto_row[col]
            if pd.notna(val):
                try:
                    lottery_numbers.add(int(val))
                except (ValueError, TypeError):
                    pass
        
        if len(lottery_numbers) < 6:
            continue  # Skip incomplete draws
        
        # Create result row
        result_row = {}
        
        # Add lottery info
        if 'Lottery No' in lotto_df.columns:
            result_row['Lottery_No'] = lotto_row['Lottery No']
        elif lotto_cols[0]:
            result_row['Lottery_No'] = lotto_row[lotto_cols[0]]
            
        if 'Lottery Date' in lotto_df.columns:
            result_row['Date'] = lotto_row['Lottery Date']
        elif len(lotto_cols) > 1:
            result_row['Date'] = lotto_row[lotto_cols[1]]
        
        result_row['Numbers'] = '-'.join(map(str, sorted(lottery_numbers)))
        
        # Check matches with each SET
        for set_name, set_numbers in sets_dict.items():
            matches = len(lottery_numbers.intersection(set_numbers))
            result_row[f'{set_name}'] = matches
        
        results.append(result_row)
        
        if idx % 200 == 0:
            print(f"Processed {idx} draws...")
    
    results_df = pd.DataFrame(results)
    return results_df


def main():
    print("Loading data...")
    lotto_df, sets_df = load_data()
    
    print("\n" + "="*50)
    print("Parsing SETS...")
    print("="*50)
    sets_dict = get_sets_from_data(sets_df)
    
    print("\n" + "="*50)
    print("Analyzing matches...")
    print("="*50)
    
    results_df = analyze_matches(lotto_df, sets_dict)
    
    # Save results
    output_file = DATA_PATH / "Lottery_Sets_Matches.xlsx"
    results_df.to_excel(output_file, index=False)
    print(f"\nResults saved to: {output_file}")
    
    # Also save as CSV
    csv_file = DATA_PATH / "Lottery_Sets_Matches.csv"
    results_df.to_csv(csv_file, index=False, encoding='utf-8-sig')
    print(f"Results also saved to: {csv_file}")
    
    # Show sample
    print("\nSample of results (first 5 rows):")
    print(results_df.head())
    
    # Statistics
    print("\n" + "="*50)
    print("Statistics - Average matches per SET:")
    print("="*50)
    set_columns = [col for col in results_df.columns if col.startswith('SET')]
    for col in set_columns:
        print(f"{col}: mean={results_df[col].mean():.2f}, max={results_df[col].max()}")


if __name__ == "__main__":
    main()
