import os
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
pd.options.mode.chained_assignment = None
sInputFileName = 'C:/DataScience/VKHCG/01-Vermeulen/02-Assess/01-EDS/02-Python/Assess-Network-Routing-Customer.csv'
sOutputFileName1 = 'C:/DataScience/VKHCG/01-Vermeulen/06-Report/01-EDS/02-Python/Report-Network-Routing-Customer.gml'
sOutputFileName2 = 'C:/DataScience/VKHCG/01-Vermeulen/06-Report/01-EDS/02-Python/Report-Network-Routing-Customer.png'
CustomerDataRaw = pd.read_csv(sInputFileName, header=0, low_memory=False, encoding="latin-1")
CustomerData = CustomerDataRaw.head(100)
G = nx.Graph()
for i in range(CustomerData.shape[0]):
    for j in range(CustomerData.shape[0]):
        Node0 = CustomerData['Customer_Country_Name'].iloc[i]
        Node1 = CustomerData['Customer_Country_Name'].iloc[j]
        if Node0 != Node1:
            G.add_edge(Node0, Node1)
for i in range(CustomerData.shape[0]):
    Node0 = CustomerData['Customer_Country_Name'].iloc[i]
    Node1 = str(CustomerData['Customer_Place_Name'].iloc[i]) + '(' + str(CustomerData['Customer_Country_Name'].iloc[i]) + ')'
    Node2 = '(' + "{:.9f}".format(CustomerData['Customer_Latitude'].iloc[i]) + ')(' + "{:.9f}".format(CustomerData['Customer_Longitude'].iloc[i]) + ')'
    if Node0 != Node1:
        G.add_edge(Node0, Node1)
    if Node1 != Node2:
        G.add_edge(Node1, Node2)
print('Graph nodes:', G.number_of_nodes())
print('Graph edges:', G.number_of_edges())
os.makedirs(os.path.dirname(sOutputFileName1), exist_ok=True)
nx.write_gml(G, sOutputFileName1)
print('GML file created:', os.path.exists(sOutputFileName1), sOutputFileName1)
plt.figure(figsize=(25, 25))
pos = nx.spectral_layout(G, dim=2)
nx.draw_networkx_nodes(G, pos, node_color='k', node_size=10, alpha=0.8)
nx.draw_networkx_edges(G, pos, edge_color='r', arrows=False, style='dashed')
nx.draw_networkx_labels(G, pos, font_size=12, font_family='sans-serif', font_color='b')
plt.axis('off')
plt.savefig(sOutputFileName2, dpi=600, bbox_inches='tight')
print('PNG file created:', os.path.exists(sOutputFileName2), sOutputFileName2)
plt.show()
plt.close()
