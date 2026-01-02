import markdown
from weasyprint import HTML
from datetime import datetime
from pathlib import Path

def markdown_to_pdf(markdown_text, output_path):
    html = markdown.markdown(markdown_text)

    styled_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{
                font-family: Arial, sans-serif;
                line-height: 1.6;
                max-width: 800px;
                margin: 40px auto;
                padding: 20px;
            }}
            h1 {{
                color: #333;
                border-bottom: 2px solid #333;
                padding-bottom: 10px;
            }}
            h2 {{
                color: #555;
                margin-top: 20px;
            }}
            ul {{
                margin: 10px 0;
            }}
        </style>
    </head>
    <body>
        {html}
    </body>
    </html>
    """

    HTML(string=styled_html).write_pdf(output_path)

def save_optimized_resume(markdown_text, output_dir, job_name=None):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"resume_{job_name}_{timestamp}.pdf" if job_name else f"resume_{timestamp}.pdf"
    output_path = Path(output_dir) / filename

    markdown_to_pdf(markdown_text, str(output_path))
    return output_path
