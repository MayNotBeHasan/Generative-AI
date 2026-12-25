# Optimized prompt library

Replace braces with your own material. The prompts are templates and have not all been benchmarked.

## Summarization

### 1. Summarization

Summarize the passage in two sentences. Preserve names, dates and quantities. Use only the passage. Passage: {text}

### 2. Summarization

Write three bullet points covering the main decisions and next actions. Mark absent actions as 'Not stated'. Text: {text}

### 3. Summarization

Summarize for a beginner in at most 60 words. Define any necessary technical term. Text: {text}

### 4. Summarization

Create a one-sentence headline and a 40-word summary of the supplied article. Avoid unsupported claims. Article: {text}

## Code generation

### 5. Code generation

Write a Python function that {task}. Include type hints and a short docstring. Return code only.

### 6. Code generation

Implement {task} in Python. Include three unit tests covering normal and boundary cases. Return one code block.

### 7. Code generation

Given this function, propose a clearer implementation with identical behavior. Explain changes briefly. Function: {code}

### 8. Code generation

Write a beginner-friendly Python example demonstrating {concept}. Include comments and sample output.

## Analysis

### 9. Analysis

Analyze the supplied survey results. List three patterns with supporting numbers and one limitation. Data: {data}

### 10. Analysis

Compare options A and B on cost, time and effort. Use a table and mark missing values as unknown. Details: {text}

### 11. Analysis

Identify claims and supporting evidence in the passage. Return a two-column table. Passage: {text}

### 12. Analysis

Review the following plan for assumptions and dependencies. List each assumption with a question to verify it. Plan: {text}

## Creative writing

### 13. Creative writing

Write a 120-word story for young readers about {topic}. Use a hopeful tone and a clear ending.

### 14. Creative writing

Draft a friendly 80-word announcement for {event}. Include only the supplied details. Details: {text}

### 15. Creative writing

Write five original titles for a blog about {topic}. Keep each under eight words.

### 16. Creative writing

Create a short dialogue between two fictional students learning {topic}. Use six turns and simple language.

## Extraction and classification

### 17. Extraction and classification

Extract name, date and amount from the text as JSON. Use null for missing values. Text: {text}

### 18. Extraction and classification

Label the text positive, neutral or negative. Return exactly one label. Text: {text}

### 19. Extraction and classification

Extract action items as a JSON list of objects with task and owner. Use null for an unknown owner. Text: {text}

### 20. Extraction and classification

Classify the request as billing, delivery or other. Return the label and one short supporting quote. Request: {text}

## Question answering

### 21. Question answering

Answer the question using only the passage. If unsupported, say 'Not stated'. Passage: {text} Question: {question}

### 22. Question answering

Answer in one sentence and include the supporting phrase from the passage. Passage: {text} Question: {question}

### 23. Question answering

Answer each numbered question using the supplied notes. Preserve numbering and flag missing answers. Notes: {text} Questions: {questions}

### 24. Question answering

Explain the answer for a beginner in three short bullets. State any uncertainty. Context: {text} Question: {question}
