import pandas as pd
sInputFileName='C:/DataScience/VKHCG/05-DS/9999-Data/Country_Code.json'
InputData=pd.read_json(sInputFileName, orient='index',encoding="latin-1") 
ProcessData=InputData
ProcessData.drop(['ISO-3-Code', 'ISO-2-CODE'], axis=1,inplace=True)
ProcessData.rename(columns={'ISO-M49': 'CountryNumber', 'Country': 'CountryName'},inplace=True)
ProcessData.set_index('CountryNumber', inplace=True)
ProcessData.sort_values('CountryName', axis=0, ascending=False, inplace=True)
print(ProcessData.head(5))
OutputData=ProcessData
sOutputFileName='C:/DataScience/VKHCG/05-DS/9999-Data/HORUS-JSONCountry.csv'
OutputData.to_csv(sOutputFileName, index = False,encoding="latin-1")
print('JSON to HORUS - Done')
