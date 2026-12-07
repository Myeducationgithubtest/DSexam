import os
import pandas as pd
ContainerFileName = 'C:/DataScience/VKHCG/03-Hillman/01-Retrieve/01-EDS/02-Python/Retrieve_Container.csv'
BoxFileName = 'C:/DataScience/VKHCG/03-Hillman/01-Retrieve/01-EDS/02-Python/Retrieve_Box.csv'
ProductFileName = 'C:/DataScience/VKHCG/03-Hillman/01-Retrieve/01-EDS/02-Python/Retrieve_Product.csv'
sFileDir = 'C:/DataScience/VKHCG/03-Hillman/01-Retrieve/01-EDS/02-Python'
os.makedirs(sFileDir, exist_ok=True)
containerLength = range(1, 21)
containerWidth = range(1, 10)
containerHeight = range(1, 6)
containerStep = 1
ContainerData = []
c = 0
for l in containerLength:
    for w in containerWidth:
        for h in containerHeight:
            c += 1
            ContainerData.append({'ShipType': 'Container', 'UnitNumber': 'C' + format(c, "06d"), 'Length': l, 'Width': w, 'Height': h, 'ContainerVolume': round((l / containerStep) * (w / containerStep) * (h / containerStep), 6)})
ContainerFrame = pd.DataFrame(ContainerData)
ContainerFrame.index.name = 'IDNumber'
print('################')
print('## Container')
print('################')
print('Rows :', ContainerFrame.shape[0])
print('Columns :', ContainerFrame.shape[1])
ContainerFrame.to_csv(ContainerFileName, index=False)
boxLength = range(1, 21)
boxWidth = range(1, 21)
boxHeight = range(1, 21)
packThick = range(0, 6)
boxStep = 10
BoxData = []
b = 0
for l in boxLength:
    for w in boxWidth:
        for h in boxHeight:
            for t in packThick:
                boxVolume = round((l / boxStep) * (w / boxStep) * (h / boxStep), 6)
                productVolume = round(((l - t) / boxStep) * ((w - t) / boxStep) * ((h - t) / boxStep), 6)
                if productVolume > 0:
                    b += 1
                    BoxData.append({'ShipType': 'Box', 'UnitNumber': 'B' + format(b, "06d"), 'Length': round(l / 10, 6), 'Width': round(w / 10, 6), 'Height': round(h / 10, 6), 'Thickness': round(t / 5, 6), 'BoxVolume': round(boxVolume, 9), 'ProductVolume': round(productVolume, 9)})
BoxFrame = pd.DataFrame(BoxData)
BoxFrame.index.name = 'IDNumber'
print('## Box ####')
print('Rows :', BoxFrame.shape[0])
print('Columns :', BoxFrame.shape[1])
BoxFrame.to_csv(BoxFileName, index=False)
productLength = range(1, 21)
productWidth = range(1, 21)
productHeight = range(1, 21)
productStep = 10
ProductData = []
p = 0
for l in productLength:
    for w in productWidth:
        for h in productHeight:
            productVolume = round((l / productStep) * (w / productStep) * (h / productStep), 6)
            if productVolume > 0:
                p += 1
                ProductData.append({'ShipType': 'Product', 'UnitNumber': 'P' + format(p, "06d"), 'Length': round(l / 10, 6), 'Width': round(w / 10, 6), 'Height': round(h / 10, 6), 'ProductVolume': round(productVolume, 9)})
ProductFrame = pd.DataFrame(ProductData)
ProductFrame.index.name = 'IDNumber'
print('## Product')
print('Rows :', ProductFrame.shape[0])
print('Columns :', ProductFrame.shape[1])
ProductFrame.to_csv(ProductFileName, index=False)
print('### Done!! ##############')
