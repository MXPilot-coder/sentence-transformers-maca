# Sentence Transformers v5.1.2 沐曦适配 · 评测

[English](EVALUATION.md) · [简体中文](EVALUATION.zh-CN.md)

## 测试输入

七条固定句子组成三条查询和四段候选文本。预期 top-1 文档下标为 [2, 0, 1]。逐个按 SHA-256 核对权重和 tokenizer 文件。

- 机器可读测试清单: [test-suite.json](test-suite.json)
- 评测入口: [evaluate.py](evaluate.py)
- 原始结果: [evaluation.json](evaluation.json)

## 如何评测

将 DELIVERY 指向本交付、UPSTREAM 指向固定上游源码目录、MODEL 指向符合 model-files.json 的本地快照。使用 Python 3.10 或更新版本、C500 mcPyTorch、Transformers 4.57.3、SciPy 1.15.3 和 scikit-learn 1.6.1。

```sh
git -C "$UPSTREAM" apply "$DELIVERY/migration.patch"
MACA_HOME=/opt/maca MACA_PATH=/opt/maca HF_HUB_OFFLINE=1 \
  python "$DELIVERY/evaluate.py" --source "$UPSTREAM" --model "$MODEL" --out evaluation.json
```

## 通过标准

- `explicit_maca_device` — 返回张量与模型均在 C500 上，并观测到显存分配。
- `embedding_cpu_gpu_parity` — 384 维有限向量按 atol=5e-4、rtol=2e-3 与 CPU 对齐。
- `retrieval_top1` — CPU 与 MACA 的 top-1 均为预期下标 [2, 0, 1]。
- `batched_order_and_normalization` — batch size 为 1 和 2 时输出保持顺序和归一化。
- `invalid_device_rejection` — 拒绝格式错误及当前不可用的设备编号。

## 覆盖限制

只覆盖一个 MiniLM 检查点和三条英文检索查询。训练、多语种检索质量、ONNX、OpenVINO 和加速比未评测。
