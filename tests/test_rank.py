import hashlib
import json
import re
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
PREFIX = "Al1ranger/measurement-rank-audit/" + "a" * 40 + "/fixtures/"
SUM = {"positive": ["EAST", "WEST"], "negative": []}
DIFFERENCE = {"positive": ["EAST"], "negative": ["WEST"]}


@pytest.fixture
def audit(direct_deploy):
    instance = direct_deploy(str(ROOT / "contracts/MeasurementRankAudit.py"))
    return instance, sys.modules[type(instance._instance).__module__]


def mock(vm, name, rows, tampered=False):
    body = (ROOT / "fixtures" / (name + ".json")).read_bytes()
    path = PREFIX + name + ".json"
    vm.clear_mocks()
    vm.mock_web(re.escape("https://raw.githubusercontent.com/" + path) + "$", {
        "method": "GET", "response": {"status": 200, "headers": {}, "body": body + (b" " if tampered else b"")},
    })
    vm.mock_llm(r".*MEASUREMENT RANK EXTRACTION.*", json.dumps({"rows": rows}))
    return path, hashlib.sha256(body).hexdigest()


def test_difference_fixes_both_quantities(audit, direct_vm):
    contract, _ = audit
    args = mock(direct_vm, "difference", [SUM, DIFFERENCE])
    key = contract.index_report(*args)
    assert key == args[1]
    assert direct_vm.run_validator()
    assert contract.get_report(key)["analysis"] == {
        "status": "UNIQUE", "rank": 2, "particular": [[10, 1], [0, 1]], "nullspace": [],
    }
    assert contract.identify(key, "[0,1]") == {"status": "IDENTIFIABLE", "value": [0, 1]}


def test_duplicate_sum_fixes_only_sum(audit, direct_vm):
    contract, _ = audit
    key = contract.index_report(*mock(direct_vm, "duplicate-sum", [SUM, SUM]))
    assert direct_vm.run_validator()
    assert contract.get_report(key)["analysis"]["rank"] == 1
    assert contract.identify(key, "[1,1]") == {"status": "IDENTIFIABLE", "value": [10, 1]}
    assert contract.identify(key, "[1,0]") == {
        "status": "UNIDENTIFIABLE", "direction": [[-1, 1], [1, 1]], "change": [-1, 1],
    }
    with direct_vm.expect_revert("Invalid contrast weights"):
        contract.identify(key, "[true,0]")


def test_validator_compares_normalized_matrix_and_full_bytes(audit, direct_vm):
    contract, _ = audit
    args = mock(direct_vm, "difference", [SUM, DIFFERENCE])
    contract.index_report(*args)
    mock(direct_vm, "difference", [{**SUM, "positive": ["WEST", "EAST"]}, DIFFERENCE])
    assert direct_vm.run_validator()
    mock(direct_vm, "difference", [SUM, SUM])
    assert not direct_vm.run_validator()
    mock(direct_vm, "difference", [SUM, DIFFERENCE], tampered=True)
    assert not direct_vm.run_validator()
    assert contract.index_report(*args) == args[1]


def test_unknown_is_not_identifiable(audit, direct_vm):
    contract, _ = audit
    key = contract.index_report(*mock(direct_vm, "difference", [SUM, None]))
    assert direct_vm.run_validator()
    assert contract.identify(key, "[1,1]") == {"status": "UNKNOWN"}


def test_exact_witnesses_against_729_small_systems(audit):
    _, module = audit
    for a, b, c, d in product((-1, 0, 1), repeat=4):
        matrix = [[a, b], [c, d]]
        rank = 2 if a * d != b * c else int(any((a, b, c, d)))
        for e, f in product((-1, 0, 1), repeat=2):
            rhs = [e, f]
            result = module.analyze(matrix, rhs, 2)
            assert result["rank"] == rank
            if result["status"] == "INCONSISTENT":
                assert rank < 2
                p, q = (Fraction(*term) for term in result["multipliers"])
                assert p * a + q * c == p * b + q * d == 0
                assert p * e + q * f == Fraction(*result["nonzero"]) != 0
                continue
            x, y = (Fraction(*entry) for entry in result["particular"])
            assert [a * x + b * y, c * x + d * y] == rhs
            assert len(result["nullspace"]) == 2 - rank
            assert result["status"] == ("UNIQUE" if rank == 2 else "AMBIGUOUS")
            for direction in result["nullspace"]:
                x, y = (Fraction(*entry) for entry in direction)
                assert (x or y) and a * x + b * y == c * x + d * y == 0
