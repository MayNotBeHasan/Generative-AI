"""Run a small, deterministic prompt comparison on FLAN-T5."""
import json
import argparse
from pathlib import Path

import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

CASES = [
    ("Summary", "The town opened a library on Monday. It has 8,000 books and will open six days a week.", "Summarize in one sentence.", "Library opened Monday, 8,000 books, six days weekly."),
    ("Summary", "Rain delayed the match until Sunday. The organizers moved the start to 10 a.m. Tickets remain valid.", "Summarize in at most 20 words. Include the new day and time.", "Match moved to Sunday at 10 a.m."),
    ("Extraction", "Invoice 42 was issued by Atlas on 3 May for $120.", "Extract invoice number and amount as 'number | amount'.", "42 | $120"),
    ("Extraction", "Mira booked a room at Pine Hotel for 12 June.", "Extract only the hotel name and date as 'hotel | date'.", "Pine Hotel | 12 June"),
    ("Classification", "The package arrived broken and I want a refund.", "Classify as positive, neutral, or negative. Output only one label.", "negative"),
    ("Classification", "The meeting is scheduled for 2 p.m. in room 4.", "Classify as positive, neutral, or negative. Output only one label.", "neutral"),
    ("Question answering", "The museum closes at 5 p.m. on weekdays and 3 p.m. on Sunday.", "When does the museum close on Sunday? Answer using only the passage.", "3 p.m."),
    ("Question answering", "The train stops in Leeds and York. The ticket costs 18 pounds.", "What is the train fare? Answer briefly using only the passage.", "18 pounds"),
    ("Question answering", "The café opens at 8 a.m. on weekdays.", "What time does it close? If the passage does not say, output 'Not stated'.", "Not stated"),
    ("Summary", "The school planted 40 trees in April. Students watered them every Friday. The project cost $600.", "Summarize in one sentence. Include the number of trees and cost.", "School planted 40 trees in April; project cost $600."),
]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="google/flan-t5-small")
    parser.add_argument("--output", default="prompt-outputs.json")
    args = parser.parse_args()
    torch.set_num_threads(4)
    tokenizer = AutoTokenizer.from_pretrained(args.model)
    model = AutoModelForSeq2SeqLM.from_pretrained(args.model).eval()

    def generate(prompt):
        encoded = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)
        with torch.inference_mode():
            ids = model.generate(**encoded, max_new_tokens=80, do_sample=False)
        return tokenizer.decode(ids[0], skip_special_tokens=True)

    rows = []
    for i, (task, source, instruction, reference) in enumerate(CASES, 1):
        basic = f"{task}: {source}" if task != "Question answering" else f"Answer the question: {instruction.split('?')[0]}? {source}"
        improved = f"{instruction}\nPassage: {source}"
        row = dict(id=i, task=task, source=source, reference=reference,
                   basic_prompt=basic, improved_prompt=improved,
                   basic_output=generate(basic), improved_output=generate(improved))
        rows.append(row)
        print(i, row["basic_output"], "|", row["improved_output"], flush=True)
    Path(args.output).write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")

if __name__ == "__main__":
    main()
