# Sentence Transformers v5.1.2 on MACA · Evaluation

[English](EVALUATION.md) · [简体中文](EVALUATION.zh-CN.md)

## Test inputs

Seven fixed sentences form three queries and four documents. The expected top-1 document indices are [2, 0, 1]. The model files are independently pinned by SHA-256.

- Machine-readable test manifest: [test-suite.json](test-suite.json)
- Evaluator: [evaluate.py](evaluate.py)
- Raw results: [evaluation.json](evaluation.json)

## How to evaluate

Set DELIVERY to this release, UPSTREAM to the pinned clean checkout, and MODEL to a local snapshot matching model-files.json. Use Python 3.10 or newer with the C500 mcPyTorch build, Transformers 4.57.3, SciPy 1.15.3 and scikit-learn 1.6.1.

```sh
git -C "$UPSTREAM" apply "$DELIVERY/migration.patch"
MACA_HOME=/opt/maca MACA_PATH=/opt/maca HF_HUB_OFFLINE=1 \
  python "$DELIVERY/evaluate.py" --source "$UPSTREAM" --model "$MODEL" --out evaluation.json
```

## Pass criteria

- `explicit_maca_device` — The returned tensor and model are on C500 and GPU memory allocation is observed.
- `embedding_cpu_gpu_parity` — All finite 384-dimensional embeddings agree with CPU at atol=5e-4 and rtol=2e-3.
- `retrieval_top1` — CPU and MACA return the same expected top-1 indices [2, 0, 1].
- `batched_order_and_normalization` — Batch sizes 1 and 2 preserve output order and normalization.
- `invalid_device_rejection` — Malformed and unavailable MetaX ordinals are rejected.

## Coverage limits

One MiniLM checkpoint and three English retrieval queries were used. The trial makes no claims about training, multilingual retrieval quality, ONNX, OpenVINO or speedup.
