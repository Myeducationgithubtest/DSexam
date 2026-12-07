import os
import pandas as pd
sFileName = r'C:\DataScience\VKHCG\01-Vermeulen\00-RawData\IP_DATA_ALL.csv'
print('Loading :', sFileName)
IP_DATA_ALL = pd.read_csv(sFileName, header=0, low_memory=False, encoding="latin-1")
sFileDir = r'C:\DataScience\VKHCG\01-Vermeulen\01-Retrieve\01-EDS\02-Python'
if not os.path.exists(sFileDir):
    os.makedirs(sFileDir)
print('Rows:', IP_DATA_ALL.shape[0])
print('Columns:', IP_DATA_ALL.shape[1])
print('### RawDataSet ##################')
for i in range(len(IP_DATA_ALL.columns)):
    print(IP_DATA_ALL.columns[i], type(IP_DATA_ALL.columns[i]))
print('### Fixed DataSet ###################################')
IP_DATA_ALL_FIX = IP_DATA_ALL.copy()
for i in range(len(IP_DATA_ALL_FIX.columns)):
    cNameOld = IP_DATA_ALL_FIX.columns[i] + ' '
    cNameNew = cNameOld.strip().replace(" ", ".")
    IP_DATA_ALL_FIX.columns.values[i] = cNameNew
    print(IP_DATA_ALL_FIX.columns[i], type(IP_DATA_ALL_FIX.columns[i]))
# print(IP_DATA_FIX.head())
print('Fixed Data Set with ID')
IP_DATA_ALL_with_ID = IP_DATA_ALL_FIX
IP_DATA_ALL_with_ID.index.names = ['RowID']
# print(IP_DATA_ALL_with_ID.head())
sFileName2 = os.path.join(sFileDir, 'Retrieve_IP_DATA.csv')
IP_DATA_ALL_with_ID.to_csv(sFileName2, index=True, encoding="latin-1")
print('### Done!! ############################################')
