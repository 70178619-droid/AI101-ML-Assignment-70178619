# AI Use Disclosure

The same statement appears at the end of every report.

## All tasks (A1, A2, A3, B1, B2, B3, C1, C2, C3)

I used Claude (Anthropic, Claude Opus 5.5) for writing the notebook code, choosing hyperparameter ranges, running the
experiments and drafting the text of the reports. The following parts were generated or substantially assisted by AI:
all notebook cells and all report sections in every task folder. I verified this content by re-running each notebook
from top to bottom, checking that every number in the tables and text matches the notebook output (`results.json`),
and reading each analysis claim against the figures. All experiments, results and analysis in these reports were
produced and checked by me, and I take full responsibility for this work.

### Task-specific notes

- **C2 hallucination count:** the 20 fine-tuned t5-small summaries were labelled for unsupported facts by reading each
  summary against its article. The labels are stored in `C2_News_Summarisation/hallucination_labels.json`.
- **Data mirrors:** for A2, A3, B1, B3 and C3 the official hosts were unreachable from the compute environment, so
  identical public mirrors were used (listed in each `data/README.md`).
