import pandas as pd
import sqlite3 as sq
conn = sq.connect('C:/DataScience/VKHCG/05-DS/9999-Data/utility.db')
sSQL='select * FROM ' +'Country_Code' + ';'
InputData=pd.read_sql_query(sSQL, conn)
ProcessData=InputData
ProcessData.drop(['ISO-3-Code', 'ISO-2-CODE'], axis=1,inplace=True)
ProcessData.rename(columns={'ISO-M49': 'CountryNumber', 'Country': 'CountryName'},inplace=True) 
ProcessData.set_index('CountryNumber', inplace=True)
ProcessData.sort_values('CountryName', axis=0, ascending=False, inplace=True)
print(ProcessData.head(5))
OutputData=ProcessData
sOutputFileName='C:/DataScience/VKHCG/05-DS/9999-Data/HORUS-CSVCountry.csv'
OutputData.to_csv(sOutputFileName, index = False,encoding="latin-1")
print('Database to HORUS - Done')

