# Step 6 - Modified to use local data folder instead of Kaggle dataset
# Replace the Kaggle fetching cells in your notebook with this code

import pandas
import os
from pathlib import Path

# =============================================================================
# REPLACE THE KAGGLE FETCHING CODE WITH LOCAL DATA LOADING
# =============================================================================

# Instead of:
# fname = 'https://www.kaggle.com/datasets/phucthaiv02/butterfly-image-classification'
# foxy._meta_data_source = fname
# foxy.fetch_kaggle_dataset(fname, 'butterfly')

# Use local data source:
foxy._meta_data_source = 'local data folder'
print("Using local data folder: ./data/")

# =============================================================================
# REPLACE CSV LOADING CODE
# =============================================================================

# Instead of:
# df_train = pandas.read_csv('/content/butterfly/butterfly-image-classification/Training_set.csv')
# df_test = pandas.read_csv('/content/butterfly/butterfly-image-classification/Testing_set.csv')

# Load from local data folder:
df_train = pandas.read_csv('./data/Training_set.csv')
print("Loaded Training_set.csv from local data folder")
print(f"Shape: {df_train.shape}")

# Note: There's no Testing_set.csv in your local data, so skip that
# df_test = pandas.read_csv('./data/Testing_set.csv')  # Skip this line

# =============================================================================
# UPDATE DATAFRAME LOADING AND PATH PREFIXING
# =============================================================================

# Instead of:
# foxy.df_butterfly = pandas.read_csv('/content/butterfly/butterfly-image-classification/Training_set.csv')

# Load from local data:
foxy.df_butterfly = pandas.read_csv('./data/Training_set.csv')

# Instead of:
# foxy.df_butterfly['filename'] = "butterfly/butterfly-image-classification/train/" + foxy.df_butterfly['filename']

# Use local train directory:
foxy.df_butterfly['filename'] = "data/train/" + foxy.df_butterfly['filename']
print("Updated filename paths to use local data/train/ directory")

# The rest of the processing remains the same:
# Convert labels from all caps to capital case
foxy.df_butterfly['label'] = foxy.df_butterfly['label'].str.capitalize()

print("Data loading completed successfully!")
print(f"Loaded {len(foxy.df_butterfly)} images from local data folder")
print("\nFirst few rows:")
print(foxy.df_butterfly.head(3))
