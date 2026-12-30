# Sentence Transformers v5.1.2 on C500

The fixed patch adds explicit MACA device selection to SentenceTransformer loading and encode. The C500 trial used MACA 3.3.0.15 and mcPyTorch 2.8.0+metax3.3.0.2. All five checks passed using the pinned MiniLM checkpoint and the included English retrieval fixture. CPU and MACA top-1 indices were [2, 0, 1]. Maximum embedding absolute error was 1.6205012798309326e-7. Peak allocated memory during GPU encoding was 225426432 bytes.

The test covers this retrieval fixture. No speedup, broad accuracy, training, or alternative inference backend is claimed.
