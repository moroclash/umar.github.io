"""Build the AI / Data Science / GenAI knowledge graph page with graphify.

Run from the repo root:
    ~/.local/share/uv/tools/graphifyy/bin/python knowledge-graph/build.py

Pipeline (same steps the /graphify skill runs):
    raw/*.md notes -> extraction JSON (graphify schema) -> build_from_json
    -> Leiden clustering -> graph.json + GRAPH_REPORT.md + site root index.html (vis.js)
The Google Analytics tag is injected into the generated HTML <head>.
"""
import json
import re
from pathlib import Path

from graphify.analyze import god_nodes, surprising_connections, suggest_questions
from graphify.build import build_from_json
from graphify.cluster import cluster, score_all
from graphify.export import to_json
from graphify.exporters.html import to_html
from graphify.report import generate

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
GA_ID = "G-7PLB156WJK"
PAGE_TITLE = "AI, Data Science &amp; GenAI Knowledge Graph"

# Concept nodes, grouped by the note that introduces them.
NODES = {
    "foundations.md": [
        "Artificial Intelligence", "Machine Learning", "Supervised Learning",
        "Unsupervised Learning", "Self-Supervised Learning", "Reinforcement Learning",
        "Linear Algebra", "Probability & Statistics", "Calculus & Optimization",
        "Gradient Descent", "Loss Function", "Overfitting", "Regularization",
        "Bias-Variance Tradeoff", "Cross-Validation", "Evaluation Metrics",
    ],
    "data_science.md": [
        "Data Science", "Data Collection", "Data Cleaning", "Exploratory Data Analysis",
        "Data Visualization", "Feature Engineering", "A/B Testing", "Hypothesis Testing",
        "Causal Inference", "SQL", "Data Warehouse", "Data Lake", "ETL", "Pandas", "MLOps",
    ],
    "classical_ml.md": [
        "Linear Regression", "Logistic Regression", "Decision Tree", "Random Forest",
        "Gradient Boosting", "Support Vector Machine", "k-Nearest Neighbors", "Naive Bayes",
        "k-Means Clustering", "Principal Component Analysis", "Scikit-learn",
    ],
    "deep_learning.md": [
        "Deep Learning", "Neural Network", "Activation Functions", "Backpropagation",
        "Dropout", "Batch Normalization", "GPUs", "Convolutional Neural Network",
        "Recurrent Neural Network", "LSTM", "Attention Mechanism", "Transformer",
        "Embeddings", "Natural Language Processing", "Computer Vision", "PyTorch", "TensorFlow",
    ],
    "genai.md": [
        "Generative AI", "Large Language Model", "GPT", "BERT", "Diffusion Models", "GAN",
        "VAE", "Multimodal Models", "Tokenization", "Pretraining", "Instruction Tuning",
        "Fine-Tuning", "RLHF", "Scaling Laws", "LoRA", "Quantization", "Prompt Engineering",
        "In-Context Learning", "Chain-of-Thought", "Hallucination",
    ],
    "llm_systems.md": [
        "Retrieval-Augmented Generation", "Vector Database", "Semantic Search", "Chunking",
        "Knowledge Graph", "GraphRAG", "graphify", "AI Agent", "Tool Use",
        "Model Context Protocol", "LLM Evaluation", "Guardrails", "AI Safety & Alignment",
        "LLMOps",
    ],
}

E, I = "EXTRACTED", "INFERRED"

# (source, relation, target, confidence, score, note stating it)
EDGES = [
    # foundations
    ("Machine Learning", "conceptually_related_to", "Artificial Intelligence", E, 1.0, "foundations.md"),
    ("Supervised Learning", "implements", "Machine Learning", E, 1.0, "foundations.md"),
    ("Unsupervised Learning", "implements", "Machine Learning", E, 1.0, "foundations.md"),
    ("Self-Supervised Learning", "implements", "Machine Learning", E, 1.0, "foundations.md"),
    ("Reinforcement Learning", "implements", "Machine Learning", E, 1.0, "foundations.md"),
    ("Self-Supervised Learning", "conceptually_related_to", "Pretraining", E, 1.0, "foundations.md"),
    ("Machine Learning", "references", "Linear Algebra", E, 1.0, "foundations.md"),
    ("Machine Learning", "references", "Probability & Statistics", E, 1.0, "foundations.md"),
    ("Gradient Descent", "implements", "Calculus & Optimization", E, 1.0, "foundations.md"),
    ("Gradient Descent", "references", "Loss Function", E, 1.0, "foundations.md"),
    ("Regularization", "rationale_for", "Overfitting", E, 1.0, "foundations.md"),
    ("Bias-Variance Tradeoff", "conceptually_related_to", "Overfitting", E, 1.0, "foundations.md"),
    ("Cross-Validation", "conceptually_related_to", "Overfitting", I, 0.85, "foundations.md"),
    ("Cross-Validation", "references", "Evaluation Metrics", I, 0.85, "foundations.md"),
    ("Evaluation Metrics", "conceptually_related_to", "Supervised Learning", I, 0.75, "foundations.md"),
    # data science
    ("Data Science", "references", "Probability & Statistics", E, 1.0, "data_science.md"),
    ("Data Science", "references", "Machine Learning", E, 1.0, "data_science.md"),
    ("Data Collection", "shares_data_with", "Data Cleaning", E, 1.0, "data_science.md"),
    ("Data Cleaning", "shares_data_with", "Exploratory Data Analysis", E, 1.0, "data_science.md"),
    ("Exploratory Data Analysis", "references", "Data Visualization", E, 1.0, "data_science.md"),
    ("Exploratory Data Analysis", "shares_data_with", "Feature Engineering", E, 1.0, "data_science.md"),
    ("Feature Engineering", "shares_data_with", "Supervised Learning", E, 1.0, "data_science.md"),
    ("Data Science", "conceptually_related_to", "Data Collection", E, 1.0, "data_science.md"),
    ("Data Science", "conceptually_related_to", "Exploratory Data Analysis", E, 1.0, "data_science.md"),
    ("A/B Testing", "references", "Hypothesis Testing", E, 1.0, "data_science.md"),
    ("Hypothesis Testing", "implements", "Probability & Statistics", E, 1.0, "data_science.md"),
    ("Causal Inference", "conceptually_related_to", "A/B Testing", E, 1.0, "data_science.md"),
    ("Data Science", "conceptually_related_to", "A/B Testing", E, 1.0, "data_science.md"),
    ("SQL", "references", "Data Warehouse", E, 1.0, "data_science.md"),
    ("ETL", "shares_data_with", "Data Lake", E, 1.0, "data_science.md"),
    ("ETL", "shares_data_with", "Data Warehouse", E, 1.0, "data_science.md"),
    ("Data Lake", "shares_data_with", "Data Collection", I, 0.85, "data_science.md"),
    ("Pandas", "implements", "Data Cleaning", I, 0.85, "data_science.md"),
    ("Pandas", "implements", "Exploratory Data Analysis", I, 0.85, "data_science.md"),
    ("MLOps", "conceptually_related_to", "Machine Learning", E, 1.0, "data_science.md"),
    ("MLOps", "references", "ETL", I, 0.75, "data_science.md"),
    # classical ML
    ("Linear Regression", "implements", "Supervised Learning", E, 1.0, "classical_ml.md"),
    ("Linear Regression", "references", "Loss Function", E, 1.0, "classical_ml.md"),
    ("Logistic Regression", "implements", "Supervised Learning", E, 1.0, "classical_ml.md"),
    ("Logistic Regression", "semantically_similar_to", "Linear Regression", I, 0.85, "classical_ml.md"),
    ("Decision Tree", "implements", "Supervised Learning", E, 1.0, "classical_ml.md"),
    ("Random Forest", "references", "Decision Tree", E, 1.0, "classical_ml.md"),
    ("Random Forest", "rationale_for", "Bias-Variance Tradeoff", E, 1.0, "classical_ml.md"),
    ("Gradient Boosting", "references", "Decision Tree", E, 1.0, "classical_ml.md"),
    ("Gradient Boosting", "semantically_similar_to", "Random Forest", I, 0.85, "classical_ml.md"),
    ("Gradient Boosting", "references", "Gradient Descent", I, 0.75, "classical_ml.md"),
    ("Support Vector Machine", "implements", "Supervised Learning", E, 1.0, "classical_ml.md"),
    ("k-Nearest Neighbors", "implements", "Supervised Learning", E, 1.0, "classical_ml.md"),
    ("Naive Bayes", "implements", "Supervised Learning", E, 1.0, "classical_ml.md"),
    ("Naive Bayes", "references", "Probability & Statistics", E, 1.0, "classical_ml.md"),
    ("k-Means Clustering", "implements", "Unsupervised Learning", E, 1.0, "classical_ml.md"),
    ("Principal Component Analysis", "implements", "Unsupervised Learning", E, 1.0, "classical_ml.md"),
    ("Principal Component Analysis", "references", "Linear Algebra", E, 1.0, "classical_ml.md"),
    ("Scikit-learn", "implements", "Random Forest", E, 1.0, "classical_ml.md"),
    ("Scikit-learn", "implements", "Support Vector Machine", E, 1.0, "classical_ml.md"),
    ("Scikit-learn", "implements", "k-Means Clustering", E, 1.0, "classical_ml.md"),
    ("Scikit-learn", "implements", "Linear Regression", E, 1.0, "classical_ml.md"),
    ("k-Nearest Neighbors", "semantically_similar_to", "Semantic Search", I, 0.75, "classical_ml.md"),
    # deep learning
    ("Deep Learning", "implements", "Machine Learning", E, 1.0, "deep_learning.md"),
    ("Deep Learning", "references", "Neural Network", E, 1.0, "deep_learning.md"),
    ("Neural Network", "references", "Activation Functions", E, 1.0, "deep_learning.md"),
    ("Backpropagation", "calls", "Gradient Descent", E, 1.0, "deep_learning.md"),
    ("Backpropagation", "implements", "Neural Network", E, 1.0, "deep_learning.md"),
    ("Dropout", "rationale_for", "Overfitting", E, 1.0, "deep_learning.md"),
    ("Dropout", "semantically_similar_to", "Regularization", I, 0.85, "deep_learning.md"),
    ("Batch Normalization", "conceptually_related_to", "Neural Network", E, 1.0, "deep_learning.md"),
    ("GPUs", "references", "Linear Algebra", E, 1.0, "deep_learning.md"),
    ("Convolutional Neural Network", "implements", "Neural Network", E, 1.0, "deep_learning.md"),
    ("Convolutional Neural Network", "conceptually_related_to", "Computer Vision", E, 1.0, "deep_learning.md"),
    ("Recurrent Neural Network", "implements", "Neural Network", E, 1.0, "deep_learning.md"),
    ("LSTM", "implements", "Recurrent Neural Network", E, 1.0, "deep_learning.md"),
    ("Transformer", "references", "Attention Mechanism", E, 1.0, "deep_learning.md"),
    ("Transformer", "rationale_for", "Recurrent Neural Network", E, 1.0, "deep_learning.md"),
    ("Transformer", "references", "Embeddings", I, 0.95, "deep_learning.md"),
    ("Transformer", "conceptually_related_to", "Natural Language Processing", E, 1.0, "deep_learning.md"),
    ("Recurrent Neural Network", "conceptually_related_to", "Natural Language Processing", E, 1.0, "deep_learning.md"),
    ("Embeddings", "references", "Linear Algebra", I, 0.85, "deep_learning.md"),
    ("PyTorch", "implements", "Backpropagation", E, 1.0, "deep_learning.md"),
    ("PyTorch", "references", "GPUs", E, 1.0, "deep_learning.md"),
    ("TensorFlow", "implements", "Backpropagation", E, 1.0, "deep_learning.md"),
    ("TensorFlow", "semantically_similar_to", "PyTorch", I, 0.95, "deep_learning.md"),
    # generative AI
    ("Generative AI", "implements", "Deep Learning", I, 0.95, "genai.md"),
    ("Generative AI", "conceptually_related_to", "Artificial Intelligence", E, 1.0, "genai.md"),
    ("Large Language Model", "implements", "Transformer", E, 1.0, "genai.md"),
    ("Large Language Model", "implements", "Generative AI", E, 1.0, "genai.md"),
    ("GPT", "implements", "Large Language Model", E, 1.0, "genai.md"),
    ("GPT", "references", "Transformer", E, 1.0, "genai.md"),
    ("BERT", "references", "Transformer", E, 1.0, "genai.md"),
    ("BERT", "conceptually_related_to", "Natural Language Processing", E, 1.0, "genai.md"),
    ("Diffusion Models", "implements", "Generative AI", E, 1.0, "genai.md"),
    ("GAN", "implements", "Generative AI", E, 1.0, "genai.md"),
    ("VAE", "implements", "Generative AI", E, 1.0, "genai.md"),
    ("VAE", "semantically_similar_to", "Diffusion Models", I, 0.75, "genai.md"),
    ("Diffusion Models", "conceptually_related_to", "Computer Vision", I, 0.85, "genai.md"),
    ("Multimodal Models", "references", "Large Language Model", E, 1.0, "genai.md"),
    ("Multimodal Models", "conceptually_related_to", "Computer Vision", E, 1.0, "genai.md"),
    ("Tokenization", "shares_data_with", "Pretraining", E, 1.0, "genai.md"),
    ("Tokenization", "shares_data_with", "Embeddings", I, 0.95, "genai.md"),
    ("Pretraining", "references", "Self-Supervised Learning", E, 1.0, "genai.md"),
    ("Pretraining", "conceptually_related_to", "Large Language Model", E, 1.0, "genai.md"),
    ("Instruction Tuning", "implements", "Fine-Tuning", E, 1.0, "genai.md"),
    ("Instruction Tuning", "conceptually_related_to", "Pretraining", E, 1.0, "genai.md"),
    ("Fine-Tuning", "references", "Supervised Learning", E, 1.0, "genai.md"),
    ("RLHF", "references", "Reinforcement Learning", E, 1.0, "genai.md"),
    ("RLHF", "rationale_for", "AI Safety & Alignment", E, 1.0, "genai.md"),
    ("RLHF", "conceptually_related_to", "Instruction Tuning", E, 1.0, "genai.md"),
    ("Scaling Laws", "references", "Loss Function", E, 1.0, "genai.md"),
    ("Scaling Laws", "conceptually_related_to", "Large Language Model", E, 1.0, "genai.md"),
    ("Scaling Laws", "references", "GPUs", I, 0.75, "genai.md"),
    ("LoRA", "implements", "Fine-Tuning", E, 1.0, "genai.md"),
    ("LoRA", "references", "Linear Algebra", I, 0.85, "genai.md"),
    ("Quantization", "conceptually_related_to", "Large Language Model", E, 1.0, "genai.md"),
    ("Prompt Engineering", "conceptually_related_to", "Large Language Model", E, 1.0, "genai.md"),
    ("In-Context Learning", "references", "Prompt Engineering", E, 1.0, "genai.md"),
    ("Chain-of-Thought", "implements", "Prompt Engineering", E, 1.0, "genai.md"),
    ("Hallucination", "conceptually_related_to", "Large Language Model", E, 1.0, "genai.md"),
    # LLM systems
    ("Retrieval-Augmented Generation", "rationale_for", "Hallucination", E, 1.0, "llm_systems.md"),
    ("Retrieval-Augmented Generation", "references", "Large Language Model", E, 1.0, "llm_systems.md"),
    ("Retrieval-Augmented Generation", "references", "Vector Database", E, 1.0, "llm_systems.md"),
    ("Vector Database", "shares_data_with", "Embeddings", E, 1.0, "llm_systems.md"),
    ("Vector Database", "implements", "Semantic Search", E, 1.0, "llm_systems.md"),
    ("Chunking", "shares_data_with", "Embeddings", E, 1.0, "llm_systems.md"),
    ("Chunking", "conceptually_related_to", "Retrieval-Augmented Generation", I, 0.85, "llm_systems.md"),
    ("GraphRAG", "references", "Knowledge Graph", E, 1.0, "llm_systems.md"),
    ("GraphRAG", "implements", "Retrieval-Augmented Generation", E, 1.0, "llm_systems.md"),
    ("graphify", "implements", "Knowledge Graph", E, 1.0, "llm_systems.md"),
    ("graphify", "references", "Large Language Model", E, 1.0, "llm_systems.md"),
    ("graphify", "semantically_similar_to", "k-Means Clustering", I, 0.65, "llm_systems.md"),
    ("AI Agent", "references", "Large Language Model", E, 1.0, "llm_systems.md"),
    ("AI Agent", "calls", "Tool Use", E, 1.0, "llm_systems.md"),
    ("AI Agent", "references", "Chain-of-Thought", E, 1.0, "llm_systems.md"),
    ("Model Context Protocol", "implements", "Tool Use", E, 1.0, "llm_systems.md"),
    ("Model Context Protocol", "conceptually_related_to", "AI Agent", E, 1.0, "llm_systems.md"),
    ("AI Agent", "semantically_similar_to", "Reinforcement Learning", I, 0.65, "llm_systems.md"),
    ("LLM Evaluation", "references", "Evaluation Metrics", E, 1.0, "llm_systems.md"),
    ("LLM Evaluation", "conceptually_related_to", "Hallucination", I, 0.85, "llm_systems.md"),
    ("Guardrails", "implements", "AI Safety & Alignment", E, 1.0, "llm_systems.md"),
    ("AI Safety & Alignment", "conceptually_related_to", "Large Language Model", E, 1.0, "llm_systems.md"),
    ("LLMOps", "references", "MLOps", E, 1.0, "llm_systems.md"),
    ("LLMOps", "references", "LLM Evaluation", I, 0.85, "llm_systems.md"),
    ("LLMOps", "references", "Prompt Engineering", E, 1.0, "llm_systems.md"),
]

HYPEREDGES = [
    ("data_science_lifecycle", "Data Science Lifecycle",
     ["Data Collection", "Data Cleaning", "Exploratory Data Analysis", "Feature Engineering"],
     "form", E, 1.0, "data_science.md"),
    ("llm_training_pipeline", "LLM Training Pipeline",
     ["Tokenization", "Pretraining", "Instruction Tuning", "RLHF"],
     "form", E, 1.0, "genai.md"),
    ("rag_stack", "RAG Stack",
     ["Chunking", "Embeddings", "Vector Database", "Retrieval-Augmented Generation"],
     "participate_in", I, 0.85, "llm_systems.md"),
]


def node_id(label: str, note: str) -> str:
    stem = re.sub(r"[^\w]", "_", Path(note).stem.lower())
    entity = re.sub(r"[^\w]+", "_", label.lower()).strip("_")
    return f"{stem}_{entity}"


def extraction() -> dict:
    ids, nodes = {}, []
    for note, labels in NODES.items():
        src = str(RAW / note)
        for label in labels:
            ids[label] = node_id(label, note)
            nodes.append({
                "id": ids[label], "label": label, "file_type": "concept",
                "source_file": src, "source_location": None, "source_url": None,
                "captured_at": None, "author": None, "contributor": None,
            })
    edges = [{
        "source": ids[s], "target": ids[t], "relation": rel, "confidence": conf,
        "confidence_score": score, "source_file": str(RAW / note),
        "source_location": None, "weight": 1.0,
    } for s, rel, t, conf, score, note in EDGES]
    hyperedges = [{
        "id": hid, "label": label, "nodes": [ids[n] for n in members], "relation": rel,
        "confidence": conf, "confidence_score": score, "source_file": str(RAW / note),
    } for hid, label, members, rel, conf, score, note in HYPEREDGES]
    coverage = {str(RAW / n): len((RAW / n).read_text().splitlines()) for n in NODES}
    return {"nodes": nodes, "edges": edges, "hyperedges": hyperedges,
            "input_tokens": 0, "output_tokens": 0, "coverage": coverage}


SITE_URL = "https://moroclash.github.io/umar.github.io/"
DESCRIPTION = "Interactive knowledge graph of AI, Data Science and Generative AI concepts, built with graphify."

# Open Graph / Twitter tags drive link previews (WhatsApp, LinkedIn, X).
# og-image.jpg is a 1200x630 snapshot of the graph; regenerate it if the graph changes a lot.
GA_SNIPPET = f"""<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="{DESCRIPTION}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE_URL}">
<meta property="og:title" content="{PAGE_TITLE}">
<meta property="og:description" content="{DESCRIPTION}">
<meta property="og:image" content="{SITE_URL}knowledge-graph/og-image.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE_URL}knowledge-graph/og-image.jpg">
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', '{GA_ID}');
</script>
"""


# Mobile: turn the fixed 280px sidebar into a slide-in drawer toggled by a button.
MOBILE_CSS = """
  #sidebar-toggle { display: none; }
  @media (max-width: 768px) {
    body { height: 100dvh; }
    #sidebar { position: fixed; top: 0; right: 0; bottom: 0; width: min(85vw, 320px); z-index: 20;
               transform: translateX(100%); transition: transform 0.25s ease; box-shadow: -4px 0 16px rgba(0,0,0,0.35);
               padding-top: 56px; }
    body.sidebar-open #sidebar { transform: translateX(0); }
    #sidebar-toggle { display: block; position: fixed; top: 12px; right: 12px; z-index: 30;
                      background: var(--panel); color: var(--text); border: 1px solid var(--border);
                      border-radius: 8px; padding: 8px 12px; font-size: 14px; cursor: pointer; }
  }
"""

MOBILE_HTML = """<button id="sidebar-toggle" type="button" aria-controls="sidebar" aria-expanded="false">Menu</button>
<script>
(function () {
  var btn = document.getElementById('sidebar-toggle');
  function setOpen(open) {
    document.body.classList.toggle('sidebar-open', open);
    btn.setAttribute('aria-expanded', String(open));
    btn.textContent = open ? 'Close' : 'Menu';
  }
  btn.addEventListener('click', function () { setOpen(!document.body.classList.contains('sidebar-open')); });
  // On mobile, show node details when a node is tapped.
  if (typeof network !== 'undefined') {
    network.on('selectNode', function () { if (window.innerWidth <= 768) setOpen(true); });
  }
})();
</script>
"""


def main() -> None:
    G = build_from_json(extraction(), root=RAW, directed=False)
    communities = cluster(G)
    cohesion = score_all(G, communities)
    # Name each community after its most connected concept.
    labels = {
        cid: G.nodes[max(members, key=G.degree)]["label"]
        for cid, members in communities.items()
    }
    gods = god_nodes(G)
    surprises = surprising_connections(G, communities)
    questions = suggest_questions(G, communities, labels)

    to_json(G, communities, str(HERE / "graph.json"), community_labels=labels, force=True)
    detection = {"total_files": len(NODES), "total_words": sum(
        len((RAW / n).read_text().split()) for n in NODES), "files": {"document": [str(RAW / n) for n in NODES]}}
    report = generate(G, communities, cohesion, labels, gods, surprises, detection,
                      {"input": 0, "output": 0}, str(RAW), suggested_questions=questions)
    (HERE / "GRAPH_REPORT.md").write_text(report, encoding="utf-8")

    out = HERE.parent / "index.html"
    to_html(G, communities, str(out), community_labels=labels)
    html = out.read_text(encoding="utf-8")
    html = re.sub(r"<title>.*?</title>", f"<title>{PAGE_TITLE}</title>", html, count=1)
    html = html.replace('<meta charset="UTF-8">', '<meta charset="UTF-8">\n' + GA_SNIPPET, 1)
    html = html.replace("</style>", MOBILE_CSS + "</style>", 1)
    html = html.replace("</body>", MOBILE_HTML + "</body>", 1)
    out.write_text(html, encoding="utf-8")
    print(f"Graph: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges, "
          f"{len(communities)} communities -> {out}")
    print("Communities:", {cid: labels[cid] for cid in communities})


if __name__ == "__main__":
    main()
