import pandas as pd

sponsors = pd.read_csv('sponsors.csv')

# sort the sponsors by region

#split title and rating
work_type = sponsors["Type & Rating"].str.split(r"(",n=1,expand=True)
sponsors["Work Type"] = work_type[0]
sponsors["Rating"] = work_type[1]
sponsors.drop(columns = "Type & Rating",inplace=True)

sponsors = sponsors.sort_values(by="Town/City")