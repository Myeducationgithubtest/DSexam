import pandas as pd
InputFileName = r'C:\DataScience\VKHCG\01-Vermeulen\00-RawData\IP_DATA_CORE.csv'
OutputFileName = r'C:\DataScience\VKHCG\01-Vermeulen\00-RawData\Retrieve_Router_Location.csv'
IP_DATA_ALL = pd.read_csv(InputFileName,header=0,low_memory=False,usecols=['Country', 'Place Name', 'Latitude', 'Longitude'],encoding='latin-1')
IP_DATA_ALL.rename(columns={'Place Name': 'Place_Name'}, inplace=True)
AllData = IP_DATA_ALL[['Country', 'Place_Name', 'Latitude']]
print(AllData)
MeanData = AllData.groupby(['Country', 'Place_Name'])['Latitude'].mean()
print(MeanData)
MeanData.to_csv(OutputFileName)
print('Output saved:', OutputFileName)
