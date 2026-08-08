import pandas as pd

def printHeader(title):

    print("\n" + "=" * 60)

    print(title)

    print("=" * 60)
 
printHeader("Series")   
years = [2011, 2012, 2013, 2014, 2015]
s_years = pd.Series(years)
print(s_years)
print(s_years.index.dtype)
print(s_years.index)
indexes=[1,2,'a','b','c']

s_years = pd.Series(years,index=indexes)
print(s_years)
print(s_years.index.dtype)

printHeader("Range indexing")
index_order = range(5)
s_years = pd.Series(years,index=index_order)
print(s_years)
print(s_years.index)

printHeader("DataFrame")
data = {'year': [2010, 2011, 2012, 2010, 2011, 2012, 2010, 2011, 2012], 
        'team': ['FCBarcelona', 'FCBarcelona', 'FCBarcelona', 'RMadrid', 'RMadrid', 
                 'RMadrid', 'ValenciaCF','ValenciaCF', 'ValenciaCF'],
        'wins':   [30, 28, 32, 29, 32, 26, 21, 17, 19],
        'draws':  [6, 7, 4, 5, 4, 7, 8, 10, 8],
        'loses': [2, 3, 2, 4, 2, 5, 9, 11, 11]
        }
print(data)
footballDF= pd.DataFrame(data)

print(footballDF)
printHeader("DataFrame Head")
print(footballDF.head())
printHeader("DataFrame Tail")
print(footballDF.tail())

index_order = ['a','b','c','d','e','f','g','h','i']

footballDF = pd.DataFrame(data, columns=['team', 'year', 'wins', 'draws', 'loses'],index=index_order)
print(footballDF.head(9))


printHeader("Create from Data Series")
years = [2011, 2012, 2013, 2014, 2015]
prices = [5000, 6000, 7000, 8000, 9000]

a= pd.Series(years)
b= pd.Series(prices)

df = pd.DataFrame({
    'years': a,
    'prices': b
})

print(df.head())
printHeader("Loading CSV into DataFrame")

df = pd.read_csv('Resume.csv')
print(df.head())

printHeader("Reading Columns")


print(df.columns)
print(df[['Resume_str','Category']].head())

printHeader("Cleaned DataFram")

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "David", "Emma"],
    "Age": [25, 30, 22, 35, 28],
    "City": ["NY", "LA", "Chicago", "Houston", "Boston"],
    "Salary": [50000, 60000, 45000, 70000, 65000],
    "Department": ["HR", "IT", "Sales", "Finance", "IT"],
    "Experience": [2, 5, 1, 8, 4],
    "Rating": [4.5, 4.8, 4.2, 4.9, 4.6]
})

print(df.iloc[1:3,3:7])
print(df.shape)
print(df.size)
print(df.values)
print(df.dtypes)
print(df.columns)
print(df.index)
printHeader("")
print(df)
printHeader("")
print(df.loc[1:3, ['Department', 'Experience']])

df2= df.loc[df['Department']=='HR', ['Experience','Rating'] ]
print(df2)
print(df2.shape)
printHeader("Loc Method")

print(df.loc[df['Department'] == "IT", ['Experience', 'Rating']].head(1))
printHeader("Direct Method")
print(df[df['Department'] == "IT"][['Experience', 'Rating']].head(2))
printHeader("Looping")
for index, row in df.iterrows():
    print(index,row['Name'])
    break
print(df[1:3])