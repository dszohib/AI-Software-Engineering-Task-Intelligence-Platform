# AI Software Engineering Task Intelligence Platform

## Overview

The **AI Software Engineering Task Intelligence Platform** is a data analytics dashboard built to explore the **SWE-Atlas-QnA dataset** from Scale AI.

The dataset contains real-world **software engineering tasks used to evaluate AI coding agents**, including problem prompts, expert reference answers, and metadata such as programming language, repository information, and task categories.

This project provides an **interactive dashboard** to analyze and visualize patterns within the dataset.

---

## Dataset

Source:
<https://huggingface.co/datasets/ScaleAI/SWE-Atlas-QnA>

Main dataset fields include:

* `task_id` – unique task identifier
* `prompt` – coding or software engineering problem
* `reference_answer` – expert-written solution
* `language` – programming language (Python, Go, C, TypeScript)
* `category` – task category
* `repository_url` – related GitHub repository

---

## Features

* Programming language distribution analysis
* Task category visualization
* Prompt complexity insights
* Interactive task explorer

---

## Tech Stack

* Python
* Hugging Face Datasets
* Pandas
* Streamlit
* Plotly

---

## Run the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run app.py
```

---

## Author

Zohib Khan

GitHub:
<https://github.com/dszohib>
# AI-Software-Engineering-Task-Intelligence-Platform
