# Agent eval protocol
These examples are task definitions, not completed AI evaluations.
1. Create a fresh disposable checkout for each case and pin model/config versions.
2. Supply the case prompt and context to your approved agent runner.
3. Permit writes only inside the checkout; fix tool, budget and network limits.
4. Run sh evals/check.sh against the resulting checkout.
5. Have an independent reviewer score the rubric against the transcript and diff.
6. Store run ID, model/config commit, checks, rubric verdict and evidence externally.
A working baseline needs a task seed that is not already solved. This repository's
finished app is an expected-outcome reference, not such a seed. Create the pre-change
seed before measuring agent performance. Do not count check.sh alone as an agent eval.
