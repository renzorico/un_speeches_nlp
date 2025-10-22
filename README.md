# 🌐 UN Speech Explorer — NLP Analysis of the UN General Debate (1946–2024)

**Explore nearly eight decades of global diplomacy through natural language processing.**
This project analyzes every United Nations General Debate speech (1946–2024) to uncover how countries talk about peace, climate, development, and human rights over time.

---

## 🚀 Project Overview

This project combines **data science**, **natural language processing (NLP)**, and **interactive visualization** to study global trends in international discourse.

**Key goals:**
- Extract and clean the full UN General Debate Corpus
- Analyze sentiment and tone evolution by country and decade
- Identify dominant topics using **LDA** and **BERTopic**
- Highlight key terms using **TF-IDF**
- Visualize everything through an interactive **Streamlit web app**

---

## 🧠 Features

- 🧹 **Data pipeline** — Automated download, extraction, and cleaning
- 💬 **Text preprocessing** — Lemmatization, tokenization, normalization
- ❤️ **Sentiment analysis** — Using VADER and TextBlob
- 🗂️ **Topic modeling** — Classical LDA and modern BERTopic
- 🔍 **Keyword extraction** — TF-IDF insights per year and region
- 📊 **Visualization** — Plotly dashboards + Streamlit interface
- ☁️ **Cloud storage** — Integrated with Google Cloud Storage (GCS)

---

## 🏗️ Project Structure

un_speeches_nlp/
├── data/
│ ├── raw/ <- Original corpus files
│ ├── interim/ <- Extracted and structured data
│ └── processed/ <- Clean and labeled datasets (ready for modeling)
├── notebooks/ <- Jupyter notebooks (cleaning, analysis, modeling)
├── src/ <- Python scripts (data and utils)
├── streamlit_app/ <- Streamlit dashboard app
│ ├── app.py
│ └── pages/
├── config/ <- Configuration files (YAML)
├── pyproject.toml <- UV + dependencies
└── README.md


---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repo
```bash
git clone https://github.com/renzorico/un_speeches_nlp.git

cd un_speeches_nlp
```

### 2️⃣ Install dependencies (using uv)

```bash
uv sync
```

### 3️⃣ Authenticate with Google Cloud

Make sure your .json service account is available and your environment variable is set:

```bash
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your-key.json"
```
### 4️⃣ Run the pipeline
Build dataset and preprocess:

```bash
python src/data/build_dataset.py
```

### 5️⃣ Start Streamlit app

```bash
cd streamlit_app
streamlit run app.py
```

## 🧮 Data Sources

Dataset:
UN General Debate Corpus
Hosted by Harvard Dataverse, containing speeches from 1946–2024.

## 🧰 Tools & Libraries

Category	Tools
Data handling	Pandas, NumPy, PyArrow
NLP	spaCy, NLTK, BERTopic, scikit-learn
Visualization	Plotly, Streamlit, Seaborn
Cloud	Google Cloud Storage, BigQuery
Environment	UV (Astral), pyenv

## 🌍 Results Preview

Year	Country	Dominant Topic	Sentiment
1992	Brazil	Climate & Sustainability	Positive
2001	USA	Peace & Security	Negative
2015	Kenya	Economic Development	Neutral

## 💡 Future Work

- Country similarity analysis using embeddings
- Geopolitical trend clustering
- Multi-language speech integration
- Topic-sentiment correlation dashboards

## 👩‍💻 Author

**Renzo Rico**
Data Scientist / NLP & Analytics Enthusiast
📍 Based in Europe
📧 [renzorico10@gmail.com]
🔗 LinkedIn · GitHub

## 🪪 License

This project is released under the MIT License — see the LICENSE file for details.

---

✅ Just replace:
- `<your-username>` with your GitHub username
- your email and LinkedIn/GitHub links in the author section

Then save, run:

```bash
git add README.md
git commit -m "docs(readme): add project overview and setup guide"
```
