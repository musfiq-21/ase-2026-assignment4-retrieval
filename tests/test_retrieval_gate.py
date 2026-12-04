"""The CI recall gate. A change that drops Recall@10 more than MARGIN below BASELINE fails the build.

BASELINE is the measured Recall@10 of the committed config.yaml on visible.jsonl.
Re-measure and update it when you change the config on purpose (decision D6).
"""
from retrieval.metrics import evaluate, load_queries

BASELINE, MARGIN = 0.909, 0.02


def test_recall_at_10_gate(retriever):
    r = evaluate(retriever, load_queries("visible.jsonl"), k=10)
    assert r.recall >= BASELINE - MARGIN, (
        f"Recall@10 fell to {r.recall:.3f}, below {BASELINE} - {MARGIN}. "
        f"Run `python -m retrieval.report --misses` to see which queries broke."
    )
