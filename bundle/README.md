# Sentence Transformers v5.1.2 on MACA

[English](README.md) · [简体中文](README.zh-CN.md)

## Migration scope

Adds explicit `maca` and `maca:N` device selection in model loading and `encode`. The alias verifies the MetaX device before using mcPyTorch.

- Pinned upstream: [dfcbbd93056c6292ee6a245c0740683a270df0b1](https://github.com/huggingface/sentence-transformers/tree/dfcbbd93056c6292ee6a245c0740683a270df0b1)
- Evaluation, test fixtures and pass criteria: [EVALUATION.md](EVALUATION.md)
- [evaluation.json](evaluation.json)
- [LICENSE](LICENSE)
- [sentence_transformers/SentenceTransformer.py](sentence_transformers/SentenceTransformer.py)
- [migration.patch](migration.patch)
- [evaluate.py](evaluate.py)

## Coverage limits

One MiniLM checkpoint and three English retrieval queries were used. The trial makes no claims about training, multilingual retrieval quality, ONNX, OpenVINO or speedup.
