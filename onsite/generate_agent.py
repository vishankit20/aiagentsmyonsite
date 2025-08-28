# generate_agent.py
import json
from jinja2 import Environment, FileSystemLoader

def generate_code_from_spec(spec_path: str, template_name: str, output_path: str):
    """
    Generates agent code from a specification file and a Jinja2 template.
    """
    # Load the specification from the JSON file
    with open(spec_path, 'r') as f:
        spec_data = json.load(f)

    # Set up Jinja2 environment
    env = Environment(loader=FileSystemLoader('.'))
    template = env.get_template(template_name)

    # Render the template with the spec data
    generated_code = template.render(spec_data)

    # Save the generated code to the output file
    with open(output_path, 'w') as f:
        f.write(generated_code)
    
    print(f"Successfully generated agent code at: {output_path}")

if __name__ == "__main__":
    # Assumes a 'spec.json' file exists with the output from Phase 1
    # For example: {"agent_creation_id": "AGT-...", "goal_analysis": ..., "agent_architecture": ...}
    generate_code_from_spec(
        spec_path="spec.json", 
        template_name="agent_template.py.j2",
        output_path="generated_agent.py"
    )