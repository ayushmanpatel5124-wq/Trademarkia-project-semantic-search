# Semantic Search System with Fuzzy Clustering and Semantic Cache

**Author:** Ayushman Patel

---

# 1. Project Overview

This project implements a **lightweight semantic search system** designed to retrieve documents based on **meaning rather than simple keyword matching**.

The system is built using:

* **Sentence Transformer embeddings**
* **FAISS vector similarity search**
* **Fuzzy clustering using Gaussian Mixture Models (GMM)**
* **Custom semantic caching**
* **FastAPI backend**
* **Streamlit UI for interaction**

The system is built on the **20 Newsgroups dataset**, which contains approximately **18,000 documents across multiple discussion topics** such as space, religion, politics, computers, electronics, sports, and science.

The objective of the project is to demonstrate how modern AI systems can improve information retrieval by combining **vector embeddings, clustering, and caching techniques**.

---

# 2. System Architecture

The system architecture follows this pipeline:

User Query
↓
Streamlit UI
↓
FastAPI Backend API
↓
Sentence Transformer Embedding
↓
Fuzzy Cluster Prediction (GMM)
↓
Semantic Cache Lookup
↓
Cache Hit → Return Cached Results
↓
Cache Miss → FAISS Vector Search
↓
Return Results and Store in Cache

This design separates **UI, API, and ML logic**, ensuring modularity and scalability.

---

# 3. Key Technologies Used

| Technology            | Purpose                           |
| --------------------- | --------------------------------- |
| FastAPI               | Backend API service               |
| Streamlit             | User interface                    |
| Sentence Transformers | Text embeddings                   |
| FAISS                 | Vector similarity search          |
| Scikit-learn          | Gaussian Mixture Model clustering |
| NumPy                 | Numerical operations              |

---

# 4. Core System Components

## 4.1 Semantic Embedding

Each document and query is converted into a **dense vector representation** using the Sentence Transformer model:

```
all-MiniLM-L6-v2
```

This model is chosen because it provides a strong balance between:

* semantic understanding
* computational efficiency
* lightweight inference

Embeddings allow the system to perform **semantic similarity comparisons** instead of keyword matching.

---

## 4.2 Vector Database (FAISS)

All document embeddings are stored in a **FAISS index**.

FAISS enables efficient **nearest neighbor search** in high-dimensional embedding spaces.

Benefits:

* extremely fast similarity search
* scalable to large datasets
* optimized for vector operations

---

## 4.3 Fuzzy Clustering

The system uses **Gaussian Mixture Models (GMM)** to cluster document embeddings.

Unlike traditional clustering (e.g., K-Means), GMM produces **probabilistic cluster assignments**, meaning a document can belong partially to multiple clusters.

This reflects real-world data where topics overlap.

Example:

A document about **space technology** might belong to:

* science cluster
* electronics cluster
* computer technology cluster

---

## 4.4 Semantic Cache

To improve performance, the system implements a **custom semantic cache**.

When a query is received:

1. The system checks if a similar query was previously processed.
2. If similarity exceeds a threshold, the cached result is returned.
3. Otherwise, a new search is performed and stored in cache.

Benefits:

* reduces computation time
* improves response speed
* avoids repeated vector searches

---

# 5. Project Directory Structure

```
semantic-search-system
│
├── app
│   ├── __init__.py
│   ├── cache.py
│   ├── clustering.py
│   ├── config.py
│   ├── engine.py
│   ├── loader.py
│   └── main.py
│
├── ui.py
├── run.py
├── requirements.txt
└── README.md
```

### File descriptions

| File          | Purpose                                     |
| ------------- | ------------------------------------------- |
| main.py       | FastAPI API endpoints                       |
| engine.py     | Core semantic search logic                  |
| loader.py     | Dataset loading and preprocessing           |
| clustering.py | Fuzzy clustering model                      |
| cache.py      | Semantic caching implementation             |
| ui.py         | Streamlit user interface                    |
| run.py        | Script to run backend and UI simultaneously |

---

# 6. Installation and Setup

## Step 1: Clone the repository

```
git clone <repository_url>
cd semantic-search-system
```

---

## Step 2: Create a virtual environment

```
python -m venv venv
```

---

## Step 3: Activate the environment

### Windows

```
venv\Scripts\activate
```

### Mac/Linux

```
source venv/bin/activate
```

---

## Step 4: Install dependencies

```
pip install -r requirements.txt
```

---

# 7. Running the System

The system consists of **two services**:

1. FastAPI backend
2. Streamlit UI

These can be started **simultaneously using a single command**.

Run:

```
python run.py
```

This command automatically launches:

FastAPI API

```
http://127.0.0.1:8000
```

Streamlit UI

```
http://localhost:8501
```

The user interacts with the system through the **Streamlit interface**.

---

# 8. Example Queries for Testing

Example queries for testing the semantic search functionality:

```
space shuttle launch
```

```
computer graphics rendering
```

```
religion and belief discussion
```

```
government political debate
```

```
hockey match results
```

---

# 9. Example API Response

```
{
  "query": "space shuttle launch",
  "cache_hit": false,
  "cluster": 4,
  "results": [
    {
      "doc_id": 2145,
      "similarity_score": 0.91
    }
  ]
}
```

Running the **same query again** will show:

```
cache_hit: true
```

demonstrating that the **semantic cache is working**.

---

# 10. Design Decisions and Justifications

### Sentence Transformers

Chosen because they provide **context-aware embeddings** suitable for semantic similarity tasks.

### FAISS

Selected for its **high-performance vector search capabilities** and scalability.

### Gaussian Mixture Model

Used to enable **fuzzy clustering**, allowing documents to belong to multiple semantic topics.

### Semantic Cache

Improves efficiency by **avoiding redundant searches for similar queries**.

---

# 11. Current Limitations

* Initial startup may take several minutes due to embedding generation.
* Cache currently persists only during runtime.
* No persistent storage for embeddings or FAISS index.

---

# 12. Possible Future Improvements

* Save and reload FAISS index for faster startup
* GPU acceleration for embedding generation
* Persistent semantic cache
* Web-based frontend instead of Streamlit
* Deployment as a production microservice

---

# 13. Conclusion

This project demonstrates a **complete semantic search pipeline**, integrating:

* modern NLP embeddings
* vector databases
* probabilistic clustering
* caching strategies
* API and UI layers

The system provides a practical example of how **AI-driven search engines can improve information retrieval by understanding semantic meaning rather than relying solely on keyword matching**.
