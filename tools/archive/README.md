# Historical package replay tools

These two retained checkers replay specific dated packages, not current provider state: [October 18](check_research_capture_20261018.py) and [October 20](check_research_recheck_20261020.py). Both use path-aware access to migrated history without rewriting original manifests and are still invoked as advisory checks. The [tool lifecycle map](../README.md) defines current execution and archive boundaries. Maintain only necessary compatible replay behavior; no acquisition or retrospective evidence creation.
