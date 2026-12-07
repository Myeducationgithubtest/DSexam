import os
import pandas as pd
import gzip as gz

InputFileName = 'C:/DataScience/VKHCG/01-Vermeulen/00-RawData/IP_DATA_ALL.csv'
OutputFileName = 'Retrieve_Online_Visitor'
sFileDir = 'C:/DataScience/VKHCG/02-Krennwallner/01-Retrieve/01-EDS/02-Python'
print('################################')
print('Loading :', InputFileName)
print('################################')
IP_DATA_ALL = pd.read_csv(InputFileName, header=0, low_memory=False, usecols=['Country', 'Place.Name', 'Latitude', 'Longitude', 'First.IP.Number', 'Last.IP.Number'])
IP_DATA_ALL.rename(columns={'Place Name': 'Place_Name', 'FirstIPNumber': 'First_IP_Number', 'Last IP Number': 'Last_IP_Number'}, inplace=True)
os.makedirs(sFileDir, exist_ok=True)
visitordata = IP_DATA_ALL.drop_duplicates(subset=None, keep='first', inplace=False)
visitordata10 = visitordata.head(10)
print('Rows :', visitordata.shape[0])
print('Columns :', visitordata.shape[1])
print('Export CSV')
sFileName2 = sFileDir + '/' + OutputFileName + '.csv'
visitordata.to_csv(sFileName2, index=False)
print('Store All:', sFileName2)
sFileName3 = sFileDir + '/' + OutputFileName + '_10.csv'
visitordata10.to_csv(sFileName3, index=False)
print('Store 10:', sFileName3)
for z in ['gzip', 'bz2', 'xz']:
    sFileName4 = sFileName2 + ('.gz' if z == 'gzip' else '.' + z)
    visitordata.to_csv(sFileName4, index=False, compression=z)
    print('Store :', sFileName4)
print('Export JSON')
for sOrient in ['split', 'records', 'index', 'columns', 'values', 'table']:
    sFileName2 = sFileDir + '/' + OutputFileName + '_' + sOrient + '.json'
    visitordata.to_json(sFileName2, orient=sOrient, force_ascii=True)
    print('Store All:', sFileName2)
    sFileName3 = sFileDir + '/' + OutputFileName + '_10_' + sOrient + '.json'
    visitordata10.to_json(sFileName3, orient=sOrient, force_ascii=True)
    print('Store 10:', sFileName3)
    sFileName4 = sFileName2 + '.gz'
    with open(sFileName2, 'rb') as file_in, gz.open(sFileName4, 'wb') as file_out:
        file_out.writelines(file_in)
    print('Store GZIP All:', sFileName4)
    sFileName5 = sFileDir + '/' + OutputFileName + '_' + sOrient + '_UnGZip.json'
    with gz.open(sFileName4, 'rb') as file_in, open(sFileName5, 'wb') as file_out:
        file_out.writelines(file_in)
    print('Store UnGZIP All:', sFileName5)
print('### Done!! ############################################')
