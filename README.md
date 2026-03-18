# 📊 Social Investment Predictor

Projeto desenvolvido como MVP para a pós-graduação, com o objetivo de aplicar técnicas de Machine Learning na classificação de empresas com potencial de investimento social.

---

## 🎯 Objetivo

Classificar empresas em:

- 🟢 Alto potencial de investimento social  
- 🟡 Baixo potencial de investimento social  

A solução permite identificar oportunidades de captação com base no perfil das empresas.

---

## 🧠 Tecnologias Utilizadas

### Machine Learning
- Python
- Scikit-Learn
- Pandas / NumPy

### Backend
- FastAPI
- Uvicorn

### Frontend
- Streamlit
- Plotly

### Testes
- PyTest

---

## 📊 Dataset

Dataset sintético com mais de 10.000 empresas, inspirado em dados da Receita Federal.

### Features:

- capital_social  
- idade_empresa  
- porte_empresa  
- cnae_setor  
- estado  
- receita_estimada  
- qtd_funcionarios  

### Target:
- empresa_investidora (0 ou 1)

---

## ⚙️ Pipeline de Machine Learning

- Carga de dados  
- Pré-processamento (One-Hot Encoding)  
- Separação treino/teste  
- Normalização  
- Modelos:
  - KNN
  - Árvore de Decisão
  - Naive Bayes
  - SVM  
- Cross-validation  
- GridSearch  
- Avaliação (Accuracy, Precision, Recall, F1-score)  
- Exportação do modelo  

---

## 🚀 Como Executar

### Instalar dependências

pip install -r requirements.txt

### Rodar backend

python -m uvicorn app:app --reload

### Rodar frontend

streamlit run app.py

---

## 👨‍💻 Autor

José Augusto Guerra da Silva
