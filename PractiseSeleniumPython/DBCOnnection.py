import pandas as pd
from PractiseSeleniumPython.engine import get_engine

engine = get_engine()


metadata_query = """ SELECT * FROM dbo.employee """
df = pd.read_sql(metadata_query,engine)
print (df)

df2 = pd.read_csv("orders.csv")
print (df2)

# Read data into DataFrame
df = pd.read_sql(metadata_query, engine)

# Close connection
engine.dispose()

# Display result
#print(df.shape)

# Row count
#print("Row Count:", len(df))

# Null check
#print(df.isnull().sum())

# Duplicate check
#print(df.duplicated().sum())

# Data type check
#print(df.dtypes)
print (df.loc[10,"FirstName"])
print (df2.loc[10,"CustomerName"])

if df.loc[10,"FirstName"] == df2.loc[10,"CustomerName"]:
    print ("values matching")

else:
    print("Values not matching")