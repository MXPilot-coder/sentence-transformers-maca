# Sentence Transformers v5.1.2 沐曦适配

[English](README.md) · [简体中文](README.zh-CN.md)

## 迁移范围

在模型加载与 `encode` 中加入 `maca` 和 `maca:N`。适配会核对设备确实为沐曦 GPU，再交给 mcPyTorch 执行。

- 上游版本: [dfcbbd93056c6292ee6a245c0740683a270df0b1](https://github.com/huggingface/sentence-transformers/tree/dfcbbd93056c6292ee6a245c0740683a270df0b1)
- 评测方法、测试集与通过标准: [EVALUATION.zh-CN.md](EVALUATION.zh-CN.md)
- [evaluation.json](evaluation.json)
- [LICENSE](LICENSE)
- [sentence_transformers/SentenceTransformer.py](sentence_transformers/SentenceTransformer.py)
- [migration.patch](migration.patch)
- [evaluate.py](evaluate.py)

## 覆盖限制

只覆盖一个 MiniLM 检查点和三条英文检索查询。训练、多语种检索质量、ONNX、OpenVINO 和加速比未评测。
