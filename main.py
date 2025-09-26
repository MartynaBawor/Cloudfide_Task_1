import pandas as pd
from solution import add_virtual_column

if __name__ == "__main__":
    df = pd.DataFrame({'quantity': [10, 3], 'price': [10, 1]})
    print("Original DataFrame:")
    print(df)

    result = add_virtual_column(df, "quantity * price", "price_total")
    print("\nDataFrame after adding virtual column:")
    print(result)