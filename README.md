# Resume Optimizer

Optimize resume for specific job descriptions using OpenAI API

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create `.env` file with your OpenAI API key:
```bash
cp .env.example .env
# Edit .env and add your API key
```

## Usage

1. Place your resume in `data/resume.md`
2. Place job description in `data/job_description.txt`
3. Run:
```bash
python main.py
```

The optimized resume PDF will be saved in the `output/` directory.
