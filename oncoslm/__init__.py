from huggingface_hub import hf_hub_download
from transformers import AutoModelForCausalLM, AutoTokenizer
from xgboost import XGBClassifier
import torch
import pickle
import pandas as pd
import numpy as np 

class OncoSLM:
    def __init__(self, tokenizer, model, survival):
        self.tokenizer = tokenizer
        self.model = model
        self.survival = survival
        self.device = 'cpu'

    def from_pretrained(model_name=None):
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForCausalLM.from_pretrained(model_name)

        survival_path = hf_hub_download(
            repo_id=model_name,
            filename="xgboost-survival-model.pk"
        )
        
        survival = pickle.load(open(survival_path, 'rb'))
        survlm = OncoSLM(tokenizer=tokenizer, model=model, survival=survival)

        return survlm

    def predict(self, prompt, **kwargs):
        return_embeddings = kwargs.get('return_embeddings', False)

        inputs = self.tokenizer(prompt, return_tensors='pt').to(self.device)
        self.model.eval()
        with torch.no_grad():
            outputs = self.model(**inputs, output_hidden_states=True, return_dict=True)
            last_hidden_state = outputs.hidden_states[-1]
            embeddings = last_hidden_state.mean(dim=1).cpu().numpy()
            risk = np.log(self.survival.predict(embeddings))

        if return_embeddings:
            return risk, embeddings
        else:
            return risk, []
    
    def to(self, device='cpu'):
        self.device = device
        self.model.to(device)