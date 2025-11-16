# Model Files Directory

Place your trained model files here for the Resume Reviewer functionality.

## Required Files

Download or copy these files from your trained model (from the Jupyter notebook):

1. **xgb_model.pkl** - Trained XGBoost classifier
2. **tfidf.pkl** - Trained TF-IDF vectorizer
3. **label_encoder.pkl** - Label encoder for job categories
4. **pdf_dataset.pkl** - Dataset with cleaned resume texts (optional but recommended for keyword extraction)

## How to Get the Files

From your Jupyter notebook, run these commands to save the model files:

```python
import pickle

# Save the models
pickle.dump(xgb, open("xgb_model.pkl", "wb"))
pickle.dump(tfidf, open("tfidf.pkl", "wb"))
pickle.dump(le, open("label_encoder.pkl", "wb"))
pickle.dump(pdf_df, open("pdf_dataset.pkl", "wb"))
```

Then copy these `.pkl` files to this directory: `backend/models/`

## Directory Structure

```
backend/
  models/
    xgb_model.pkl
    tfidf.pkl
    label_encoder.pkl
    pdf_dataset.pkl
```

## Note

If model files are not present, the API will return an error message indicating that models need to be loaded.
The application will still run, but resume review functionality will not work until the model files are added.

