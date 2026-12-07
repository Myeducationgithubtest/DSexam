import pandas as pd
import sqlite3 as sq
conn1 = sq.connect('C:/DataScience/VKHCG/99-DW/datawarehouse.db')
conn2 = sq.connect('C:/DataScience/VKHCG/99-DW/datamart.db')
sTable = 'Dim-BMI'
print('Loading : C:/DataScience/VKHCG/99-DW/datawarehouse.db Table:', sTable)
sSQL = "SELECT * FROM [Dim-BMI];"
PersonFrame0 = pd.read_sql_query(sSQL, conn1)
sSQL = """SELECT Height, Weight, Indicator,
CASE Indicator
    WHEN 1 THEN 'Pip'
    WHEN 2 THEN 'Norman'
    WHEN 3 THEN 'Grant'
    ELSE 'Sam'
END AS Name
FROM [Dim-BMI]
WHERE Indicator > 2
ORDER BY Height, Weight;"""
PersonFrame1 = pd.read_sql_query(sSQL, conn1)
DimPersonIndex = PersonFrame1.set_index('Indicator')
sTable = 'Dim-BMI Secure'
print('Storing : C:/DataScience/VKHCG/99-DW/datamart.db\nTable:', sTable)
DimPersonIndex.to_sql(sTable, conn2, if_exists='replace')
print('Loading : C:/DataScience/VKHCG/99-DW/datamart.db Table:', sTable)
PersonFrame2 = pd.read_sql_query('SELECT * FROM [Dim-BMI Secure];', conn2)
print('Full Data Set (Rows):', PersonFrame0.shape[0])
print('Full Data Set (Columns):', PersonFrame0.shape[1])
print('Secure Data Set (Rows):', PersonFrame2.shape[0])
print('Secure Data Set (Columns):', PersonFrame2.shape[1])
conn1.close()
conn2.close()
