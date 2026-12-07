import os
import pandas as pd
import xml.etree.ElementTree as ET
def df2xml(data):
    root = ET.Element('root')
    for _, row in data.iterrows():
        entry = ET.SubElement(root, 'entry')
        for column in data.columns:
            child = ET.SubElement(entry, 'field', name=str(column))
            child.text = 'n/a' if pd.isna(row[column]) else str(row[column])
    return ET.tostring(root, encoding='utf-8', xml_declaration=True)
def xml2df(xml_data):
    root = ET.fromstring(xml_data)
    all_records = []
    for entry in root:
        record = {}
        for field in entry:
            record[field.attrib['name']] = field.text
        all_records.append(record)
    return pd.DataFrame(all_records)
InputFileName = 'C:/DataScience/VKHCG/01-Vermeulen/00-RawData/IP_DATA_ALL.csv'
OutputFileName = 'Retrieve_Online_Visitor.xml'
sFileDir = 'C:/DataScience/VKHCG/02-Krennwallner/01-Retrieve/01-EDS/02-Python'
print('Loading :', InputFileName)
IP_DATA_ALL = pd.read_csv(InputFileName, header=0, low_memory=False)
IP_DATA_ALL.rename(columns={'PlaceName': 'Place_Name', 'FirstIPNumber': 'First_IP_Number', 'Last IP Number': 'Last_IP_Number', 'Post Code': 'Post_Code'}, inplace=True)
os.makedirs(sFileDir, exist_ok=True)
visitordata = IP_DATA_ALL.head(10000)
print('Original Subset Data Frame')
print('Rows :', visitordata.shape[0])
print('Columns :', visitordata.shape[1])
print(visitordata)
print('Export XML')
sXML = df2xml(visitordata)
sFileName = sFileDir + '/' + OutputFileName
with open(sFileName, 'wb') as file_out:
    file_out.write(sXML)
print('Store XML:', sFileName)
with open(sFileName, 'rb') as file_in:
    xml_data = file_in.read()
unxmlrawdata = xml2df(xml_data)
print('Raw XML Data Frame')
print('Rows :', unxmlrawdata.shape[0])
print('Columns :', unxmlrawdata.shape[1])
print(unxmlrawdata)
unxmldata = unxmlrawdata.drop_duplicates(subset=None, keep='first', inplace=False)
print('Deduplicated XML Data Frame')
print('Rows :', unxmldata.shape[0])
print('Columns :', unxmldata.shape[1])
print(unxmldata)
#print('### Done!!#########')
