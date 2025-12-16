import pandas as pd

df = {"Name" : ["Faizan", "Ramsha", "Shayan","salman","imran","irfan"],
"Age" : ["32", "26", "2","20","28","25"],
"city" : ["Chennai","Sembakkam","Chennai-Sembakkam","Chennai","Sembakkam","Chennai-Sembakkam"]}
df = pd.DataFrame(df)
df2 = pd.read_csv("orders.csv")
#print(df)
#print(df2)
#df.head()
#df.tail()
#print(df.head())
#print(df.tail())
#df.to_csv("test.csv")
print(len(df))
print(len(df2))
print(df2.head())

