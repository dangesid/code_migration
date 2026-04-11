from pathlib import Path

BASE = Path("polyglot_ai")

files = [
    "app/main.py",
    "app/config.py",
    "app/state.py",
    "agents/anonymizer.py",
    "agents/parser.py",
    "agents/context_builder.py",
    "agents/ir_generator.py",
    "agents/semantic_mapper.py",
    "agents/code_generator.py",
    "agents/validator.py",
    "ir/schema.py",
    "ir/transformer.py",
    "langgraph_flow/graph.py",
    "llm/openai_client.py",
    "llm/hf_client.py",
    "parsers/tree_sitter_setup.py",
    "security/sanitizer.py",
    "utils/logger.py",
    "utils/helpers.py",
    ".env",
    "requirements.txt",
    "README.md",
]

print(f"Creating '{BASE}' project structure...\n")

for f in files:
    path = BASE / f
    path.parent.mkdir(parents=True, exist_ok=True)
    path.touch()
    print(f"  created  {path}")

print(f"\nDone! All files created under '{BASE}/'")