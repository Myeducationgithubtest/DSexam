import pandas as pd
InputFileName = r'C:\DataScience\VKHCG\01-Vermeulen\00-RawData\IP_DATA_CORE.csv'
OutputFileName = r'C:\DataScience\VKHCG\01-Vermeulen\00-RawData\Retrieve_Router_Location.csv'
IP_DATA_ALL = pd.read_csv(InputFileName,header=0,low_memory=False,usecols=['Country', 'Place Name', 'Latitude', 'Longitude'],encoding='latin-1')
IP_DATA_ALL.rename(columns={'Place Name': 'Place_Name'}, inplace=True)
LondonData = IP_DATA_ALL.loc[IP_DATA_ALL['Place_Name'] == 'London']
AllData = LondonData[['Country', 'Place_Name', 'Latitude']]
print('All Data')
print(AllData)
MeanData = AllData.groupby(['Country', 'Place_Name'])['Latitude'].mean()
StdData = AllData.groupby(['Country', 'Place_Name'])['Latitude'].std()
print('Outliers')
UpperBound = float(MeanData.iloc[0] + StdData.iloc[0])
print('Higher than', UpperBound)
OutliersHigher = AllData[AllData['Latitude'] > UpperBound]
print(OutliersHigher)
LowerBound = float(MeanData.iloc[0] - StdData.iloc[0])
print('Lower than', LowerBound)
OutliersLower = AllData[AllData['Latitude'] < LowerBound]
print(OutliersLower)
print('Not Outliers')
OutliersNot = AllData[
    (AllData['Latitude'] >= LowerBound) &
    (AllData['Latitude'] <= UpperBound)
]
print(OutliersNot)
# Save the results to the output CSV file
with open(OutputFileName, 'w', encoding='utf-8') as file:
    file.write('Outlier Analysis for London\n\n')
    file.write('Higher Outliers\n')
    OutliersHigher.to_csv(file, index=False)
    file.write('\nLower Outliers\n')
    OutliersLower.to_csv(file, index=False)
    file.write('\nNot Outliers\n')
    OutliersNot.to_csv(file, index=False)

print('Output saved:', OutputFileName)
