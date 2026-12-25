# Generative AI & LLM Development

## Week 1 — Generative AI and Language Model Fundamentals

This coursework explores prompt design, language model fundamentals and practical
text generation in Jupyter Notebook. The project includes a written assignment,
measured prompt comparisons, a summarizer, a writing assistant and a tokenizer experiment.

## Objectives

- Explain tokens, context windows, embeddings, inference, attention and hallucinations.
- Design prompts for summarization, extraction, classification and question answering.
- Compare basic and improved prompts on ten examples using actual model outputs.
- Build a local summarizer with input validation and selectable output budgets.
- Compare BPE, WordPiece and SentencePiece unigram tokenization on one corpus.
- Create reusable writing prompts and demonstrate a verifiable worked solution.

## Project structure

```text
Generative-AI-Week-1/
├── assignment/
│   ├── Assignment-1.pdf
│   ├── Prompt-Evaluation.xlsx
│   ├── Optimized-Prompts.md
│   ├── Persona-Prompt-Library.md
│   ├── prompt-outputs.json
│   └── run_prompt_evaluation.py
├── mini-project/
│   ├── AI-Text-Summarizer.ipynb
│   ├── AI-Writing-Assistant.ipynb
│   ├── Tokenizer-Comparison.ipynb
│   ├── evaluation-results.md
│   └── requirements.txt
├── README.md
└── .gitignore
```

## Technologies

- Python, Jupyter Notebook and PyTorch
- Hugging Face Transformers and Tokenizers
- SentencePiece
- Optional OpenAI and Gemini APIs for writing drafts

## Windows setup

Install Python 3.11 or newer with the Python launcher or a working `python` command.
The notebooks were executed with Python 3.13 on Windows using CPU inference.
Open PowerShell in the cloned repository folder and run

```powershell
python -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -r .\mini-project\requirements.txt
& .\.venv\Scripts\python.exe -m notebook
```

Open a notebook from the Jupyter file browser and select **Run All Cells**.
The first local model run downloads weights from Hugging Face and needs internet
access and several hundred megabytes of disk space. Subsequent runs can use the
local model cache. CPU execution may take a few minutes.

To open the summarizer directly

```powershell
& .\.venv\Scripts\python.exe -m notebook .\mini-project\AI-Text-Summarizer.ipynb
```

Google Colab can also open the notebooks. Install the packages listed in
`mini-project/requirements.txt` in a Colab cell before running the notebook.

## Notebooks

### AI Text Summarizer

The notebook uses [Falconsai/text_summarization](https://huggingface.co/Falconsai/text_summarization),
a T5-small encoder-decoder model fine-tuned for summarization. The model accepts
the source passage directly. The function uses deterministic beam search,
limits output tokens and cleans some trailing fragments.

Edit `USER_TEXT` and `SUMMARY_LENGTH` to try a passage. Choose `short`, `medium`
or `long`. Set `USE_INPUT` to `True` for a single-line input prompt.
Empty text and inputs above 512 tokens are rejected with a clear message.
Split longer documents into smaller passages and review the results together.
Length settings are maximum token budgets and summaries may finish early.

The final section reruns five synthetic examples. The manual review is in
[evaluation-results.md](mini-project/evaluation-results.md).

### AI Writing Assistant

Choose a blog, email, code explanation or social post template. Edit the task,
content, audience, format, temperature and provider in the example cell.
The default `local` provider uses [FLAN-T5-small](https://huggingface.co/google/flan-t5-small).
Temperature zero uses deterministic decoding. Positive values enable sampling.
Formats include plain text, Markdown and a JSON draft field.

The local model can repeat input, miss instructions or invent details. Review
every draft before use. The worked arithmetic example includes an independently
calculated answer because the model can make mistakes.

Optional `openai` and `gemini` providers use the respective APIs. Set
`OPENAI_API_KEY` and `OPENAI_MODEL`, or `GEMINI_API_KEY` and `GEMINI_MODEL`,
in the environment before launching Jupyter. Choose an available model that
supports temperature. These calls send your content to the selected provider
and may incur charges. The adapters were tested with simulated responses.
Live API calls were not tested.

### Tokenizer Comparison

The notebook trains small BPE and WordPiece tokenizers with Hugging Face
Tokenizers and a SentencePiece unigram tokenizer on the same twelve sentences.
It prints pieces, token IDs and counts for shared test sentences. Vocabulary
IDs are specific to each tokenizer and training ties can change the vocabulary
between runs. The small corpus is intended for learning.

## Assignment evaluation

[Assignment-1.pdf](assignment/Assignment-1.pdf) explains the fundamentals and
compares prompting, retrieval-augmented generation and fine-tuning.
[Prompt-Evaluation.xlsx](assignment/Prompt-Evaluation.xlsx) contains ten
basic and improved prompt pairs, actual outputs, manual scores and review notes.
The [prompt library](assignment/Optimized-Prompts.md) contains 24 templates and
the [persona library](assignment/Persona-Prompt-Library.md) contains five system prompts.

FLAN-T5-small scored 2/10 correct for basic prompts and 3/10 for improved prompts.
Instruction passes were 8/10 and 5/10 respectively. Basic prompts often have
fewer explicit constraints, so the instruction scores are not directly comparable
as a measure of overall quality. The experiment used deterministic generation
with a 512-token input limit and up to 80 new tokens.

To reproduce the raw outputs from the repository root

```powershell
& .\.venv\Scripts\python.exe .\assignment\run_prompt_evaluation.py --output .\prompt-outputs-rerun.json
```

The script downloads the model on first use. Scores in the workbook are manual
reviews of the saved outputs and are not automatically updated by this command.

## Summarizer evaluation

Five synthetic passages were evaluated on CPU. No unsupported claims were
identified in the five final summaries. The model preserved 13 of 19 listed
facts, and none of the summaries retained every listed fact. The scientific
example omitted a limitation of the study. See the report for the exact inputs,
outputs and fact-by-fact judgments. This small sample cannot establish general accuracy.

## References

- [T5 summarization model card](https://huggingface.co/Falconsai/text_summarization)
- [FLAN-T5-small model card](https://huggingface.co/google/flan-t5-small)
- [Hugging Face Transformers documentation](https://huggingface.co/docs/transformers)
- [OpenAI text generation documentation](https://developers.openai.com/api/docs/guides/text)
- [Gemini generateContent documentation](https://ai.google.dev/api/generate-content)
