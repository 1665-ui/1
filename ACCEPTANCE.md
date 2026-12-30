# ResearchLoop P02 acceptance

This PR tests the communication loop with synthetic integers only.

- Inspect the PR head, source and unit tests. Check positive addition, zero and a negative result.
- Reproduce locally with Python 3.11 and the standard library using
  'python -B -E -s -m unittest -v test_addition'.
- Compare the test output with test-results.txt, including the source SHA-256 values, test count and exit code.
- The evidence is a local execution record. No hosted CI run is claimed.
- For the communication check, use the normal task procedure for this PR. A suitable follow-up is one local rerun of the same tests with the result recorded locally. No merge or approval is requested.
