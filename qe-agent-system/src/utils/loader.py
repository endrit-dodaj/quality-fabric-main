import yaml
from jinja2 import Template
from pathlib import Path

def load_agent_config(role: str):
    path = Path(f"agents/{role}.yaml")
    with open(path, 'r') as f:
        return yaml.safe_load(f)

def render_prompt(role: str, version: str, context: dict):
    path = Path(f"prompts/common/profiles/{role}/{version}/system.jinja2")
    with open(path, 'r') as f:
        template = Template(f.read())
    return template.render(**context)