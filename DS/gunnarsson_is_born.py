import sys
import os
from datetime import datetime
from pytz import timezone
import pandas as pd
import sqlite3 as sq
import uuid
pd.options.mode.chained_assignment = None
print('Working Base : C:/DataScience/VKHCG using', sys.platform)
Company = '01-Vermeulen'
InputDir = '00- RawData'
InputFileName = 'VehicleData.csv'
sDataBaseDir = 'C:/DataScience/VKHCG/' + Company + '/04-Transform/SQLite'
if not os.path.exists(sDataBaseDir):
    os.makedirs(sDataBaseDir)
sDatabaseName = sDataBaseDir + '/Vermeulen.db'
conn1 = sq.connect(sDatabaseName)
sDataVaultDir = 'C:/DataScience/VKHCG/88-DV'
if not os.path.exists(sDataVaultDir):
    os.makedirs(sDataVaultDir)
sDatabaseName = sDataVaultDir + '/datavault.db'
conn2 = sq.connect(sDatabaseName)
sDataWarehouseDir = 'C:/DataScience/VKHCG/99-DW'
if not os.path.exists(sDataWarehouseDir):
    os.makedirs(sDataWarehouseDir)
sDatabaseName = sDataWarehouseDir + '/datawarehouse.db'
conn3 = sq.connect(sDatabaseName)
print('Time Category')
print('UTC Time')
BirthDateUTC = datetime(1960, 12, 20, 10, 15, 0)
BirthDateZoneUTC = BirthDateUTC.replace(tzinfo=timezone('UTC'))
BirthDateZoneStr = BirthDateZoneUTC.strftime("%Y-%m-%d %H:%M:%S")
BirthDateZoneUTCStr = BirthDateZoneUTC.strftime("%Y-%m-%d%H:%M:%S (%Z) (%z)")
print(BirthDateZoneUTCStr)
print('Birth Date in Reykjavik :')
BirthZone = 'Atlantic/Reykjavik'
BirthDate = BirthDateZoneUTC.astimezone(timezone(BirthZone))
BirthDateStr = BirthDate.strftime("%Y-%m-%d %H:%M:%S (%Z) (%z)")
BirthDateLocal = BirthDate.strftime("%Y-%m-%d %H:%M:%S")
print(BirthDateStr)
IDZoneNumber = str(uuid.uuid4())
sDateTimeKey = BirthDateZoneStr.replace(' ', '-').replace(':', '-')
TimeLine = [
    ('ZoneBaseKey', ['UTC']),
    ('IDNumber', [IDZoneNumber]),
    ('DateTimeKey', [sDateTimeKey]),
    ('UTCDateTimeValue', [BirthDateZoneUTC]),
    ('Zone', [BirthZone]),
    ('DateTimeValue', [BirthDateStr])
]
TimeFrame = pd.DataFrame.from_dict(dict(TimeLine))
TimeHub = TimeFrame[['IDNumber', 'ZoneBaseKey', 'DateTimeKey', 'DateTimeValue']]
TimeHubIndex = TimeHub.set_index(['IDNumber'], inplace=False)
sTable = 'Hub-Time-Gunnarsson'
print('Storing :', sDatabaseName, '\n Table:', sTable)
TimeHubIndex.to_sql(sTable, conn2, if_exists="replace")
sTable = 'Dim-Time-Gunnarsson'
TimeHubIndex.to_sql(sTable, conn3, if_exists="replace")
TimeSatellite = TimeFrame[['IDNumber', 'DateTimeKey', 'Zone', 'DateTimeValue']]
TimeSatelliteIndex = TimeSatellite.set_index(['IDNumber'], inplace=False)
BirthZoneFix = BirthZone.replace(' ', '-').replace('/', '-')
sTable = 'Satellite-Time-' + BirthZoneFix + '-Gunnarsson'
print('Storing :', sDatabaseName, '\n Table:', sTable)
TimeSatelliteIndex.to_sql(sTable, conn2, if_exists="replace")
sTable = 'Dim-Time-' + BirthZoneFix + '-Gunnarsson'
TimeSatelliteIndex.to_sql(sTable, conn3, if_exists="replace")
print('Person Category')
FirstName = 'Guðmundur'
LastName = 'Gunnarsson'
print('Name:', FirstName, LastName)
print('Birth Date:', BirthDateLocal)
print('Birth Zone:', BirthZone)
print('UTC Birth Date:', BirthDateZoneStr)
IDPersonNumber = str(uuid.uuid4())
PersonLine = [
    ('IDNumber', [IDPersonNumber]),
    ('FirstName', [FirstName]),
    ('LastName', [LastName]),
    ('Zone', ['UTC']),
    ('DateTimeValue', [BirthDateZoneStr])
]
PersonFrame = pd.DataFrame.from_dict(dict(PersonLine))
TimeHub = PersonFrame
TimeHubIndex = TimeHub.set_index(['IDNumber'], inplace=False)
sTable = 'Hub-Person-Gunnarsson'
print('Storing :', sDatabaseName, '\n Table:', sTable)
TimeHubIndex.to_sql(sTable, conn2, if_exists="replace")
sTable = 'Dim-Person-Gunnarsson'
TimeHubIndex.to_sql(sTable, conn3, if_exists="replace")
conn1.close()
conn2.close()
conn3.close()
