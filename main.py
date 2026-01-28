import pandas as pd
import numpy as np

if __name__ == "__main__" : 
    df = pd.read_csv("./parcours_explorateur.csv", sep=";")
    starting_nodes = df[df["type_aretes"] == "depart"]["noeud_amont"].values
    print(starting_nodes)

