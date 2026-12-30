# When can a request fail even with a missing premise?

**Synthetic research example, revision 0.1.0.** A caller asks whether a request
meets two conditions. The record must accept the requested kind and the request
must be within the limit. The caller supplies the second check as a boolean.
There is no limit calculation, write, product assessment or qualification.

## Run the example offline

From the index root use Python 3.12 and the clean local `READER` checkout
described in [ADOPTION.md](../ADOPTION.md#records-and-replay). In a POSIX shell
run the demo and the index tests with the governed reader.

```sh
set -eu
test "$(git -C "$READER" rev-parse HEAD)" = "a86b40ced8a6c064b47033a14bcfcbd16f16a35f"
PYTHONPATH="$READER" python -BS -m research.conjunction
PYTHONPATH="$READER" python -BS -m unittest discover -s tests -v
```

The first table in the [demo](conjunction.py) evaluates one record at a time.
Read the decision and evidence status together. With an active rule, an
over-limit request fails even if the accepted kind is unknown. The trace must
still identify the missing field. A decision of `null` means withheld.

| Accepted kind | Within limit | Over limit | Field gap |
| --- | --- | --- | --- |
| Yes | true | false | None |
| No | false | false | None |
| Unknown, withdrawn or disputed | null | false | acceptsKind |

The [tests](../tests/test_conjunction.py) use a fixed truth table for both
operand orders. They vary the evidence on the record, field and rule separately.
If the rule itself is blocked, the demo withholds the decision even when the
request is over the limit. Missing or ill-typed arguments are rejection cases.
The example follows the [interpretation profile](https://github.com/software-commons/.github/blob/6f4a00c43d0fa31469294469ce9df0bf785f534f/docs/standards/INTERPRETATION_1.md#operation-profiles).
The status strings and exact trace shape are reader regression checks.

## Two open counterexamples

The second table asks for an absent record by a valid string identifier.
The original prediction was rejection in all three rows. The active rule
rejected the request. With withdrawn or conflicting rule evidence, the local
probes returned `null`, traced only the rule and listed no missing fields.
These two observations disagree with the original prediction. The tests
preserve that disagreement. They do not settle which check should take
precedence. An empty field list here cannot confirm the record exists.

## Optional comparison with 1.2.0

Set `PROBE_READER` to a separate clean local checkout for this experiment.
Only this invocation uses the optional reader. The adopted reader and all
protected checks remain unchanged.

```sh
set -eu
test "$(git -C "$PROBE_READER" rev-parse HEAD)" = "b355a05503c26869b1909bf85651a12dc406533e"
PYTHONPATH="$PROBE_READER" python -BS -m research.conjunction --probe-1-2-0
```

A repeat can check local behavior under these inputs. The example cannot
establish equivalence between readers or resolve a contested premise.
