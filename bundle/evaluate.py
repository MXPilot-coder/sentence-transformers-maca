"""Independent acceptance for the Sentence Transformers explicit MACA device path."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

import torch


def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--source', type=Path, required=True)
    p.add_argument('--model', type=Path, required=True)
    p.add_argument('--fixture', type=Path, default=Path(__file__).with_name('retrieval-fixture.json'))
    p.add_argument('--out', type=Path, required=True)
    args = p.parse_args()
    sys.path.insert(0, str(args.source.resolve()))
    from sentence_transformers import SentenceTransformer, __version__
    from sentence_transformers.SentenceTransformer import _resolve_maca_device

    if __version__ != '5.1.2':
        raise RuntimeError('evaluator requires Sentence Transformers v5.1.2')
    model_spec = json.loads(Path(__file__).with_name('model-files.json').read_text(encoding='utf-8'))
    for name, expected in model_spec['files'].items():
        if sha(args.model / name) != expected:
            raise RuntimeError('fixed model file digest mismatch: ' + name)
    fixture = json.loads(args.fixture.read_text(encoding='utf-8'))
    torch.set_num_threads(2)
    torch.set_float32_matmul_precision('highest')
    cpu = SentenceTransformer(str(args.model), device='cpu', local_files_only=True)
    gpu = SentenceTransformer(str(args.model), device='maca:0', local_files_only=True)
    texts = fixture['queries'] + fixture['documents']
    torch.cuda.reset_peak_memory_stats()
    options = dict(convert_to_tensor=True, normalize_embeddings=True, show_progress_bar=False)
    with torch.inference_mode():
        ref = cpu.encode(texts, batch_size=2, **options)
        device_values = gpu.encode(texts, device='maca:0', batch_size=2, **options)
        torch.cuda.synchronize()
        peak = torch.cuda.max_memory_allocated()
        got = device_values.cpu()
        serial = gpu.encode(texts, device='maca', batch_size=1, **options).cpu()
    count = len(fixture['queries'])
    top1 = lambda values: (values[:count] @ values[count:].T).argmax(dim=1).tolist()
    def rejects(device):
        try:
            _resolve_maca_device(device)
        except ValueError:
            return True
        return False
    smi = subprocess.check_output(['mx-smi'], text=True, timeout=8)
    version = re.search(r'MACA Version:\s*([\d.]+)', smi)
    if not version:
        raise RuntimeError('unable to identify MACA version')
    atol, rtol = fixture['atol'], fixture['rtol']
    checks = {
        'explicit_maca_device': {'passed': device_values.is_cuda and gpu.device.type == 'cuda' and peak > 0,
                                 'peak_allocated_bytes': peak},
        'embedding_cpu_gpu_parity': {'passed': bool(torch.isfinite(got).all()) and got.shape == (len(texts), fixture['embedding_dimension']) and
                                     torch.allclose(ref, got, atol=atol, rtol=rtol), 'max_abs_error': (ref-got).abs().max().item()},
        'retrieval_top1': {'passed': top1(ref) == top1(got) == fixture['expected_top1'], 'cpu': top1(ref), 'maca': top1(got)},
        'batched_order_and_normalization': {'passed': torch.allclose(serial, got, atol=atol, rtol=rtol) and
                                            torch.allclose(got.norm(dim=1), torch.ones(len(texts)), atol=atol, rtol=0)},
        'invalid_device_rejection': {'passed': rejects('maca:-1') and rejects(f'maca:{torch.cuda.device_count()}')},
    }
    props = torch.cuda.get_device_properties(0)
    result = {'passed': all(case['passed'] for case in checks.values()), 'device': props.name,
              'visible_vram_bytes': props.total_memory, 'framework': torch.__version__, 'maca_version': version[1],
              'patch_sha256': sha(Path(__file__).with_name('migration.patch')), 'fixture_sha256': sha(args.fixture),
              'model_revision': model_spec['revision'], 'checks': checks}
    args.out.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result), flush=True)
    return 0 if result['passed'] else 1


if __name__ == '__main__':
    sys.exit(main())
