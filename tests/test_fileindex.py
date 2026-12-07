import pytest
import desktop.fileindex as mod

CASES = [
    ("fdx_index_prebuild", (1,)),
    ("fdx_watch_insert", (1,)),
    ("fdx_fulltext", (1,)),
    ("fdx_low_priority", (1,)),
    ("fdx_rename_update", (1,)),
    ("fdx_relevance_sort", (1,)),
    ("load_fileindex", (1,)),
    ("build_fileindex", (1,)),
    ("render_fileindex", (1,)),
    ("validate_fileindex", (1,)),
    ("metrics_fileindex", (1,)),
    ("audit_fileindex", (1,)),
    ("fallback_fileindex", (1,)),
    ("determinism_fileindex", (1,)),
    ("replay_fileindex", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
