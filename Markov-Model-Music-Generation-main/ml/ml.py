import pandas as pd
from transformers import BertModel, BertTokenizer
import torch

# Load data from Excel file
input_file = 'ml/training (1).xlsx'
df = pd.read_excel(input_file)

# Initialize the tokenizer and model for BERT
tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")
model = BertModel.from_pretrained("bert-base-uncased")

def get_embeddings(text, tokenizer, model):
    # Tokenize and get embeddings
    inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True)
    with torch.no_grad():
        outputs = model(**inputs)
    return outputs.last_hidden_state.mean(dim=1).squeeze().numpy()

# Generate embeddings for each text entry in the DataFrame
df['embeddings'] = df['text_column'].apply(lambda x: get_embeddings(x, tokenizer, model))

# Convert embeddings to list format for saving
df['embeddings'] = df['embeddings'].apply(lambda x: x.tolist())

# Save the DataFrame with embeddings to a new Excel file
output_file = '/mnt/data/training_bert_embeddings.xlsx'
df.to_excel(output_file, index=False)
