import re

file_path = 'e:/Ready projects/Parth/ML Feature Selection Study/README.md'
with open(file_path, 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Remove the "This project demonstrates:" section completely
if '**⭐ This project demonstrates:**' in text:
    text = text.split('**⭐ This project demonstrates:**')[0].strip()
elif '**This project demonstrates:**' in text:
    text = text.split('**This project demonstrates:**')[0].strip()

# 2. Swap Architecture and Tech Stack
# Extract Tech Stack
tech_stack_pattern = r'(## 🛠️ Tech Stack\n\n- \*\*scikit-learn.*?- \*\*XGBoost/LightGBM\*\* - Tree-based importance\n)'
tech_stack_match = re.search(tech_stack_pattern, text, flags=re.DOTALL)

arch_pattern = r'(## 📐 Architecture\n\n### ML Pipeline Architecture\n!\[Feature Selection Study\]\(feature_selection_architecture\.png\)\n\*Comprehensive comparison of filter, wrapper, and embedded feature selection methods\*\n)'
arch_match = re.search(arch_pattern, text, flags=re.DOTALL)

if tech_stack_match and arch_match:
    ts_text = tech_stack_match.group(1)
    ar_text = arch_match.group(1)
    
    # Replace them in the text
    text = text.replace(ts_text + '\n---\n\n', '')
    text = text.replace(ar_text, ts_text + '\n---\n\n' + ar_text)

# 3. Add Final Results and Industry Use Cases at the end
additional_content = """

---

## Final Results (RFE vs SHAP)

**Comparing Feature Selection Techniques: Recursive Feature Elimination (RFE) vs SHAP**
- **Baseline Accuracy (All 30 Features):** 97.37%
- **RFE Accuracy (Top 10 Features):** 97.37% (Performance maintained with 66% fewer features)
- **SHAP Accuracy (Top 10 Features):** 96.49% (Slight drop, prioritizing stability and interpretability)

**Conclusion:**
- **RFE** successfully removes redundant features without hurting predictive performance. It is ideal for performance-driven, compact models.
- **SHAP** favors global explainability and trust over aggressive optimization, making it perfect for regulated domains.

---

## Industry Applications: When and Where to Use

This feature selection framework is highly applicable in production environments depending on the business objective:

### 1. High-Performance & Low-Latency Systems (Use RFE)
- **AdTech & Real-Time Bidding (RTB):** Reducing feature space speeds up inference time to meet strict latency constraints (e.g., <50ms).
- **High-Frequency Trading:** Helps in selecting the most predictive pricing signals quickly while dropping noise.
- **IoT Edge AI:** Deploying ML models on edge devices with limited memory where compact feature sets are mandatory.

### 2. Regulated & Trust-Critical Domains (Use SHAP)
- **Healthcare & Diagnostics:** Using SHAP-based selection ensures the top features align with medical domain intuition, making predictions trustworthy for doctors.
- **Credit Scoring & Finance:** Ensures compliance with regulations (like GDPR) requiring models to provide 'Right to Explanation' for denied credit applications.
- **Fraud Detection:** Helps investigators understand exactly which user behaviors are flagging transactions as fraudulent.
"""

text += additional_content

# 4. Remove all emojis
# A list of emojis present in the text
emojis_to_remove = ['✅', '🔹', '🎯', '⚠️', '💡', '📐', '🛠️', '📊', '💰', '🔄', '🚀', '🔥', '⭐']
for emoji in emojis_to_remove:
    text = text.replace(emoji + ' ', '')
    text = text.replace(emoji, '')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(text)

print("Update successfully applied.")
