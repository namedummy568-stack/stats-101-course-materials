import pandas as pd

def clean_data(df):
    # Drop rows with any missing values
    df_cleaned = df.dropna()
    
    # Convert 'age' column to integer
    if 'age' in df_cleaned.columns:
        df_cleaned['age'] = df_cleaned['age'].astype(int)
        
    # Remove duplicate rows
    df_cleaned = df_cleaned.drop_duplicates()
    
    return df_cleaned

if __name__ == "__main__":
    # Example usage:
    data = {'name': ['Alice', 'Bob', 'Charlie', 'Alice', None],
            'age': [24, 27, 22, 24, 30],
            'city': ['New York', 'Los Angeles', 'Chicago', 'New York', 'Houston']}
    df = pd.DataFrame(data)
    
    print("Original DataFrame:")
    print(df)
    
    cleaned_df = clean_data(df.copy())
    
    print("\nCleaned DataFrame:")
    print(cleaned_df)
