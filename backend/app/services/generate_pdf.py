import os
import subprocess

COMPILED_DIR = "compiled"
os.makedirs(COMPILED_DIR, exist_ok=True)

def compile_latex_to_pdf(latex_str : str, resume_id : int) -> str :
  base_path = "resume_"+ str(resume_id)
  tex_path = os.path.join(COMPILED_DIR, f"{base_path}.tex")
  pdf_path = os.path.join(COMPILED_DIR, f"{base_path}.pdf")

  with open(tex_path, "w", encoding="utf-8") as f:
    f.write(latex_str)
  try:
    subprocess.run(
      ["tectonic", tex_path, "--outdir", COMPILED_DIR],
      check= True,
      stdout= subprocess.PIPE,
      stderr= subprocess.PIPE
    )
  except subprocess.CalledProcessError as e:
    raise RuntimeError("LaTeX compilation failed") from e
  if not os.path.exists(pdf_path):
    raise FileNotFoundError("PDF Generation Failed")
  return pdf_path