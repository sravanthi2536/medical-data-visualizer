import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Load data
df = pd.read_csv("medical_examination.csv")

# Add overweight column
df["overweight"] = ...

# Normalize cholesterol and gluc
df["cholesterol"] = ...
df["gluc"] = ...

def draw_cat_plot():
    # code here
    return fig

def draw_heat_map():
    # code here
    return fig
