import imageio.v2 as imageio
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
sInputFileName='C:/DataScience/VKHCG/05-DS/9999-Data/Angus.jpg'
InputData = imageio.imread(sInputFileName)
ProcessRawData=InputData.flatten()
y = InputData.shape[2]
x = int(ProcessRawData.shape[0] / y)
ProcessData = pd.DataFrame(np.reshape(ProcessRawData, (x, y)))
sColumns = ['Red', 'Green', 'Blue', 'Alpha'] if y == 4 else ['Red', 'Green', 'Blue']
ProcessData.columns = sColumns
ProcessData.index.names =['ID']
plt.imshow(InputData)
plt.show(block=False)
OutputData = ProcessData
sOutputFileName = 'C:/DataScience/VKHCG/05-DS/9999-Data/HORUS-Picture.csv'
OutputData.to_csv(sOutputFileName, index=False)
print('Picture to HORUS - Done')
