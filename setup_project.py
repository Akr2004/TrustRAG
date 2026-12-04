from pathlib import Path

ROOT = Path(__file__).resolve().parent

directories = [
    "data/raw",
    "data/processed",
    "data/evaluation",
    "notebooks",
    "src/ingestion",
    "src/retrieval",
    "src/generation",
    "src/extraction",
    "src/calculator",
    "src/calibration",
    "src/evaluation",
    "src/graph",
    "api",
    "frontend",
    "experiments",
    "tests",
    "reports",
    "configs"
]

files = [
    "src/retrieval/sparse.py",
    "src/retrieval/dense.py",
    "src/retrieval/hybrid.py",
    "api/main.py",
    "frontend/app.py",
    "Dockerfile",
    "docker-compose.yml",
    "requirements.txt",
    ".env.example",
    "ARCHITECTURE.md",
    "decisions.md",
    "README.md"
]

# Create folders
for directory in directories:
    path = ROOT / directory
    path.mkdir(parents=True, exist_ok=True)
    (path / ".gitkeep").touch(exist_ok=True)

# Create files
for file in files:
    (ROOT / file).touch(exist_ok=True)

# Initialize Python packages
(ROOT / "src/__init__.py").touch(exist_ok=True)

for directory in (ROOT / "src").iterdir():
    if directory.is_dir():
        (directory / "__init__.py").touch(exist_ok=True)

print("TrustRAG project structure created successfully!")