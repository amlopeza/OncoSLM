# OncoSLM

## Usage
```python
from oncoslm import OncoSLM

device = 'cpu'
model = OncoSLM.from_pretrained('amlopeza/SurvLM')
model.to(device)

prompt = '''
Context: This is a cancer patient with the following characteristics:
 * Gender: Male
 * History of PDL-1: No
 * Age of the patient: 75
 * Cancer stage: Stage 4
 * Mutations history: PIK3C2G, FLT4, PIK3R3, BLM, MAP3K1, CCNE1, ATR, BRIP1, TSHR, SDHA, RET, PTPRD, FBXW7, NSD1, PDGFRA, AXIN2, TP53, SMARCA4, PTPRT, HGF, DOT1L, KDM5A, PTPRS, CREBBP, KMT2C, ATRX
 * HER2 status: No
 * Treatment history: CISPLATIN, ETOPOSIDE, CARBOPLATIN, PEMBROLIZUMAB
'''

model.predict(prompt)

```