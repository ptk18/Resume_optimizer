from src.config import RESUME_PATH, JOB_DESC_PATH, OUTPUT_DIR
from src.optimizer import read_file, optimize_resume
from src.pdf_generator import save_optimized_resume

def main():
    resume_md = read_file(RESUME_PATH)
    job_description = read_file(JOB_DESC_PATH)

    optimized_resume = optimize_resume(resume_md, job_description)

    output_path = save_optimized_resume(optimized_resume, OUTPUT_DIR)
    print(f"Optimized resume saved to: {output_path}")

if __name__ == "__main__":
    main()
