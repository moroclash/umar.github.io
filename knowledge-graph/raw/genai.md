# Generative AI

Generative AI creates new text, images, audio, and code by learning data distributions.

## Model families
- Large Language Model (LLM): a Transformer trained to predict the next token.
- GPT family: decoder-only Transformers; BERT: encoder-only, used for understanding.
- Diffusion Models generate images by learning to reverse noise.
- GAN: generator vs discriminator game. VAE: encoder-decoder with a latent distribution.
- Multimodal Models combine text, image, and audio (vision-language models).

## Training pipeline
1. Tokenization splits text into tokens.
2. Pretraining with Self-Supervised Learning on huge corpora.
3. Instruction Tuning (supervised Fine-Tuning) teaches the model to follow instructions.
4. RLHF uses Reinforcement Learning from human preference data for Alignment.

Scaling Laws: loss improves predictably with more parameters, data, and compute.

## Efficiency
- LoRA fine-tunes small low-rank adapters instead of all weights.
- Quantization stores weights in fewer bits for cheaper inference.

## Using models
- Prompt Engineering shapes outputs through instructions and examples.
- In-Context Learning: the model learns from examples inside the prompt.
- Chain-of-Thought prompting elicits step-by-step reasoning.
- Hallucination: confident but false outputs; mitigated by grounding.
