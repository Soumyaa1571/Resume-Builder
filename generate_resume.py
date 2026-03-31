import subprocess
import tempfile
import os
from jinja2 import Environment, FileSystemLoader

def generate_resume(data):
    env = Environment(loader=FileSystemLoader("templates"))
    
    template = env.get_template("resume.tex")
    
    latex_code = template.render(**data)

    with tempfile.TemporaryDirectory() as tmpdir:
        tex_path = os.path.join(tmpdir, "resume.tex")

        with open(tex_path, "w", encoding="utf-8") as f:
            f.write(latex_code)

        subprocess.run(
            ["tectonic", "resume.tex"],
            cwd=tmpdir,
            check=True
        )

        pdf_path = os.path.join(tmpdir, "resume.pdf")
        final_pdf = "temp/resume.pdf"

        os.makedirs("temp", exist_ok=True)
        with open(pdf_path, "rb") as src, open(final_pdf, "wb") as dst:
            dst.write(src.read())

    return final_pdf