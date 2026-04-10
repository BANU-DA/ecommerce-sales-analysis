import pandas as pd
df=pd.read_csv("C:/Users/user/Downloads/e-commerce.csv")
print(df)

print(df.head())
print(df.shape)
print(df.columns)
print(df.info())

# data cleaning
print(df.isnull(). sum())

# remove null values
df = df.dropna()

# remove duplicates
df = df.drop_duplicates()
print(df)

# correct data types
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Delivery_Date'] = pd.to_datetime(df['Delivery_Date'])

# add new column

df['Total_Amount'] = df['Quantity'] * df['Price'] - df['Discount']
print(df[['Quantity','Price','Discount','Total_Amount']].head())

      #  round values
df['Total_Amount'] = df['Total_Amount'].round(2)
print(df['Total_Amount'].head())

      #  cleaned data save
df.to_csv("cleaned_data.csv", index=False)