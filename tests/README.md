# Offline regression tests

Active synthetic checks cover daily-package custody, monitoring projections, new record entrypoints, observation semantics, OpenAIRE projection, transport and independent contract/runtime validation. See [tool lifecycle and test commands](../tools/README.md). Run `python -B -m unittest discover -s tests`; fixture changes test actual implementation behavior, never count as provider observations or scientific acceptance.
