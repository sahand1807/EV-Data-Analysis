"""
Utility functions for EV Data Analysis project.

This module contains reusable helper functions for data processing,
visualization, and analysis.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


def missing_value_summary(df):
    """
    Generate a summary of missing values in a DataFrame.

    Parameters:
    -----------
    df : pandas.DataFrame
        Input DataFrame to analyze

    Returns:
    --------
    pandas.DataFrame
        Summary with columns: Total, Percent, Data Type
    """
    missing = pd.DataFrame({
        'Total': df.isnull().sum(),
        'Percent': (df.isnull().sum() / len(df)) * 100,
        'Data Type': df.dtypes
    })
    missing = missing[missing['Total'] > 0].sort_values('Total', ascending=False)
    return missing


def plot_distribution(df, column, figsize=(10, 6), bins=30):
    """
    Plot distribution of a numeric column with histogram and KDE.

    Parameters:
    -----------
    df : pandas.DataFrame
        Input DataFrame
    column : str
        Column name to plot
    figsize : tuple
        Figure size (width, height)
    bins : int
        Number of histogram bins
    """
    plt.figure(figsize=figsize)
    sns.histplot(data=df, x=column, kde=True, bins=bins)
    plt.title(f'Distribution of {column}')
    plt.xlabel(column)
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.show()


def detect_outliers_iqr(df, column):
    """
    Detect outliers using the Interquartile Range (IQR) method.

    Parameters:
    -----------
    df : pandas.DataFrame
        Input DataFrame
    column : str
        Column name to analyze

    Returns:
    --------
    pandas.Series
        Boolean series indicating outliers (True = outlier)
    """
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = (df[column] < lower_bound) | (df[column] > upper_bound)
    return outliers


def save_figure(filename, folder='../reports/figures/', dpi=300):
    """
    Save the current matplotlib figure to the reports folder.

    Parameters:
    -----------
    filename : str
        Name of the file (without path)
    folder : str
        Folder path to save the figure
    dpi : int
        Resolution (dots per inch)
    """
    import os
    os.makedirs(folder, exist_ok=True)
    plt.savefig(f"{folder}{filename}", dpi=dpi, bbox_inches='tight')
    print(f"Figure saved: {folder}{filename}")


def correlation_heatmap(df, figsize=(12, 10), annot=True):
    """
    Generate a correlation heatmap for numeric columns.

    Parameters:
    -----------
    df : pandas.DataFrame
        Input DataFrame
    figsize : tuple
        Figure size (width, height)
    annot : bool
        Whether to annotate cells with correlation values
    """
    numeric_df = df.select_dtypes(include=[np.number])

    plt.figure(figsize=figsize)
    sns.heatmap(numeric_df.corr(), annot=annot, cmap='coolwarm',
                center=0, fmt='.2f', square=True, linewidths=1)
    plt.title('Correlation Heatmap')
    plt.tight_layout()
    plt.show()


# Add more utility functions as needed throughout the project
