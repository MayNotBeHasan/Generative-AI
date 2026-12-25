# Summarizer evaluation

Five synthetic English passages were summarized on CPU using [Falconsai/text_summarization](https://huggingface.co/Falconsai/text_summarization). The notebook's `summarize` function was used with the medium setting, four beams, deterministic beam search with sampling disabled and a maximum of 60 new tokens. The actual budget is also capped at 85% of the input token count, with a minimum budget of five. The function removes some stray punctuation and trailing fragments.
## Results at a glance

Factual consistency — 5/5 summaries contained no identified unsupported claim.
Complete coverage — 0/5 summaries retained every listed fact.
Fact coverage — 13/19 listed facts preserved.


## Method

Each output was checked manually against the original. A fact counts as preserved only when all details in its bullet are present. Factual consistency checks whether the summary contradicts or invents a claim. Coverage checks how many listed facts survive. These five examples are illustrative and do not establish general model accuracy.

## 1. News

### Original input

Riverton opened a new public library on Monday. The building contains 8,000 books and 40 study seats. The council spent 350,000 dollars on the project. The library will open six days a week.

### Generated summary

Riverton opened a new public library on Monday. The building contains 8,000 books and 40 study seats. The council spent 350,000 dollars on the project.

### Fact review

- Preserved — Riverton opened a public library on Monday
- Preserved — 8,000 books and 40 study seats
- Preserved — Council spent $350,000
- Missing — Open six days a week

**Accuracy assessment** — No unsupported claim found in this output. Coverage is 3/4 facts. Opening days are omitted.

## 2. Scientific report

### Original input

A research team tested a solar coating on 60 panels for eight weeks. The coated panels produced 6 percent more electricity on average than the uncoated panels. The team said the trial was small and did not establish long-term performance.

### Generated summary

A research team tested a solar coating on 60 panels for eight weeks. The coated panels produced 6 percent more electricity on average than the uncoated panels.

### Fact review

- Preserved — 60 panels tested for eight weeks
- Preserved — Coated panels produced 6% more electricity on average
- Missing — Small trial did not establish long-term performance

**Accuracy assessment** — No unsupported claim found in this output. Coverage is 2/3 facts. The small trial and lack of long-term evidence are omitted. This qualification matters when interpreting the result.

## 3. Meeting minutes

### Original input

The design team met on Thursday. They approved the revised homepage design and postponed the mobile layout review until 18 July. Priya will send the updated mockups by Tuesday. The budget discussion was moved to the next meeting.

### Generated summary

The design team met on Thursday. They approved the revised homepage design and postponed the mobile layout review until 18 July. Priya will send the updated mockups by Tuesday.

### Fact review

- Preserved — Homepage design approved
- Preserved — Mobile layout review postponed until 18 July
- Preserved — Priya sends mockups by Tuesday
- Missing — Budget discussion moved to next meeting

**Accuracy assessment** — No unsupported claim found in this output. Coverage is 3/4 facts. The budget discussion moving to the next meeting is omitted.

## 4. Customer email

### Original input

Hello, I received order 781 on Friday. The desk lamp was damaged, but the two notebooks were fine. I would like a replacement lamp sent to the same address. Please let me know when it can ship.

### Generated summary

Hello, I received order 781 on Friday. The desk lamp was damaged, but the notebooks were fine. I would like a replacement lamp sent to the same address.

### Fact review

- Preserved — Order 781 received Friday
- Missing — Lamp damaged and two notebooks fine
- Preserved — Customer requests replacement lamp to same address
- Missing — Customer asks for shipping timing

**Accuracy assessment** — No unsupported claim found in this output. Coverage is 2/4 facts. The count of two notebooks and the request for shipping timing are omitted.

## 5. Travel notice

### Original input

The ferry to West Island will be suspended on Wednesday because of maintenance. A replacement bus leaves the harbor at 9 a.m. and 1 p.m. Tickets already purchased will be accepted on the bus. Ferry service is expected to resume on Thursday.

### Generated summary

Tickets already purchased will be accepted on the bus. Ferry service is expected to resume on Thursday. The ferry to West Island will be suspended on Wednesday because of maintenance.

### Fact review

- Preserved — Wednesday ferry suspended for maintenance
- Missing — Replacement bus at 9 a.m. and 1 p.m.
- Preserved — Existing tickets accepted
- Preserved — Ferry expected to resume Thursday

**Accuracy assessment** — No unsupported claim found in this output. Coverage is 3/4 facts. The replacement bus departure times are omitted.

## Interpretation

The model retained the main statements but omitted secondary details. The scientific example lost an important limitation. Review summaries against the source before relying on them. The post-processing can also remove information when a generated sentence is cut short.
