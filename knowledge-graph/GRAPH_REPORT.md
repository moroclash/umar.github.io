# Graph Report - raw  (2026-11-29)

## Corpus Check
- 6 files · ~942 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 93 nodes · 140 edges · 10 communities
- Extraction: 81% EXTRACTED · 19% INFERRED · 0% AMBIGUOUS · INFERRED: 26 edges (avg confidence: 0.83)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Data Science
- Machine Learning
- Large Language Model
- Linear Algebra
- Pretraining
- Supervised Learning
- AI Agent
- Overfitting
- Embeddings
- k-Means Clustering

## God Nodes (most connected - your core abstractions)
1. `Large Language Model` - 13 edges
2. `Machine Learning` - 10 edges
3. `Supervised Learning` - 10 edges
4. `Transformer` - 7 edges
5. `Neural Network` - 6 edges
6. `Generative AI` - 6 edges
7. `Linear Algebra` - 5 edges
8. `Data Science` - 5 edges
9. `Exploratory Data Analysis` - 5 edges
10. `Embeddings` - 5 edges

## Surprising Connections (you probably didn't know these)
- `AI Agent` --semantically_similar_to--> `Reinforcement Learning`  [INFERRED] [semantically similar]
  llm_systems.md → foundations.md
- `LoRA` --references--> `Linear Algebra`  [INFERRED]
  genai.md → foundations.md
- `k-Nearest Neighbors` --implements--> `Supervised Learning`  [EXTRACTED]
  classical_ml.md → foundations.md
- `Naive Bayes` --implements--> `Supervised Learning`  [EXTRACTED]
  classical_ml.md → foundations.md
- `Feature Engineering` --shares_data_with--> `Supervised Learning`  [EXTRACTED]
  data_science.md → foundations.md

## Hyperedges (group relationships)
- **Data Science Lifecycle** — data_science_data_collection, data_science_data_cleaning, data_science_exploratory_data_analysis, data_science_feature_engineering [EXTRACTED 1.00]
- **LLM Training Pipeline** — genai_tokenization, genai_pretraining, genai_instruction_tuning, genai_rlhf [EXTRACTED 1.00]
- **RAG Stack** — llm_systems_chunking, deep_learning_embeddings, llm_systems_vector_database, llm_systems_retrieval_augmented_generation [INFERRED 0.85]

## Communities (10 total, 0 thin omitted)

### Community 0 - "Data Science"
Cohesion: 0.15
Nodes (16): Naive Bayes, A/B Testing, Causal Inference, Data Cleaning, Data Collection, Data Lake, Data Science, Data Visualization (+8 more)

### Community 1 - "Machine Learning"
Cohesion: 0.19
Nodes (13): Activation Functions, Batch Normalization, Computer Vision, Convolutional Neural Network, Deep Learning, Neural Network, Artificial Intelligence, Machine Learning (+5 more)

### Community 2 - "Large Language Model"
Cohesion: 0.31
Nodes (9): Attention Mechanism, LSTM, Natural Language Processing, Recurrent Neural Network, Transformer, BERT, GPT, Large Language Model (+1 more)

### Community 3 - "Linear Algebra"
Cohesion: 0.28
Nodes (9): Backpropagation, GPUs, PyTorch, TensorFlow, Calculus & Optimization, Gradient Descent, Linear Algebra, Loss Function (+1 more)

### Community 4 - "Pretraining"
Cohesion: 0.22
Nodes (9): Reinforcement Learning, Self-Supervised Learning, Fine-Tuning, Instruction Tuning, LoRA, Pretraining, RLHF, AI Safety & Alignment (+1 more)

### Community 5 - "Supervised Learning"
Cohesion: 0.39
Nodes (8): Decision Tree, Gradient Boosting, Linear Regression, Logistic Regression, Random Forest, Scikit-learn, Support Vector Machine, Supervised Learning

### Community 6 - "AI Agent"
Cohesion: 0.29
Nodes (8): MLOps, Chain-of-Thought, In-Context Learning, Prompt Engineering, AI Agent, LLMOps, Model Context Protocol, Tool Use

### Community 7 - "Overfitting"
Cohesion: 0.29
Nodes (8): Dropout, Bias-Variance Tradeoff, Cross-Validation, Evaluation Metrics, Overfitting, Regularization, Hallucination, LLM Evaluation

### Community 8 - "Embeddings"
Cohesion: 0.33
Nodes (7): k-Nearest Neighbors, Embeddings, Tokenization, Chunking, Retrieval-Augmented Generation, Semantic Search, Vector Database

### Community 9 - "k-Means Clustering"
Cohesion: 0.33
Nodes (6): k-Means Clustering, Principal Component Analysis, Unsupervised Learning, graphify, GraphRAG, Knowledge Graph

## Knowledge Gaps
- **12 isolated node(s):** `Calculus & Optimization`, `Data Visualization`, `Causal Inference`, `SQL`, `Activation Functions` (+7 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 12 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Machine Learning` connect `Machine Learning` to `Data Science`, `Linear Algebra`, `Pretraining`, `Supervised Learning`, `AI Agent`, `k-Means Clustering`?**
  _High betweenness centrality (0.371) - this node is a cross-community bridge._
- **What connects `Calculus & Optimization`, `Data Visualization`, `Causal Inference` to the rest of the system?**
  _12 weakly-connected nodes found - possible missing edges._
- **Why does `Large Language Model` connect `Large Language Model` to `Machine Learning`, `Linear Algebra`, `Pretraining`, `AI Agent`, `Overfitting`, `Embeddings`, `k-Means Clustering`?**
  _High betweenness centrality (0.292) - this node is a cross-community bridge._
- **Why does `Supervised Learning` connect `Supervised Learning` to `Data Science`, `Machine Learning`, `Pretraining`, `Overfitting`, `Embeddings`?**
  _High betweenness centrality (0.225) - this node is a cross-community bridge._