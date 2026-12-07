import pandas as pd
import sqlite3 as sq
conn1 = sq.connect('C:/DataScience/VKHCG/99-DW/datawarehouse.db')
conn2 = sq.connect('C:/DataScience/VKHCG/99-DW/datamart.db')
sTable = 'Dim-BMI'
print('Loading : C:/DataScience/VKHCG/99-DW/datawarehouse.db Table:', sTable)
sSQL = "SELECT * FROM [Dim-BMI];"
PersonFrame0 = pd.read_sql_query(sSQL, conn1)
sSQL = """SELECT PersonID, Height, Weight, bmi, Indicator
FROM [Dim-BMI]
WHERE Height > 1.5 AND Indicator = 1
ORDER BY Height, Weight;"""
PersonFrame1 = pd.read_sql_query(sSQL, conn1)
DimPersonIndex = PersonFrame1.set_index('PersonID')
sTable = 'Dim-BMI-Horizontal'
print('Storing : C:/DataScience/VKHCG/99-DW/datamart.db\nTable:', sTable)
DimPersonIndex.to_sql(sTable, conn2, if_exists='replace')
print('Loading : C:/DataScience/VKHCG/99-DW/datamart.db Table:', sTable)
PersonFrame2 = pd.read_sql_query("SELECT * FROM [Dim-BMI-Horizontal];", conn2)
print('Full Data Set (Rows):', PersonFrame0.shape[0])
print('Full Data Set (Columns):', PersonFrame0.shape[1])
print('Horizontal Data Set (Rows):', PersonFrame2.shape[0])
print('Horizontal Data Set (Columns):', PersonFrame2.shape[1])
conn1.close()
conn2.close()
