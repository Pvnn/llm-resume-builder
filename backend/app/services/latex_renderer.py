from jinja2 import Template

# TEMPLATE_DIR = os.environ.get("TEMPLATE_DIR", "templates")
# env = Environment(
#     loader=FileSystemLoader(TEMPLATE_DIR),
#     autoescape=False,  # LaTeX is not HTML, don't escape
#     trim_blocks=False,
#     lstrip_blocks=False
# )

def render_latex(data : dict, latex_source : str) -> str :
  template = Template(latex_source)
  return template.render(data) 