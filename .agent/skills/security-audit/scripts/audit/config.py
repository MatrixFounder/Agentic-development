"""Configuration constants for the security audit scanner."""

from pathlib import Path

SEVERITY_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}

SKIP_DIRS = {
    'node_modules', '.git', 'dist', 'build', '__pycache__', '.venv', 'venv', '.next',
    '.cache', '.idea', '.vscode', 'vendor', 'tmp', 'coverage', '.tox', '.mypy_cache',
    '.terraform', '.pulumi',
}

# JavaScript and TypeScript sources, ES and CommonJS module extensions included.
JS_EXTENSIONS = ('.js', '.mjs', '.cjs', '.ts', '.mts', '.cts')

CODE_EXTENSIONS = {
    *JS_EXTENSIONS, '.jsx', '.tsx', '.py', '.go', '.java',
    '.rb', '.php', '.sol', '.rs', '.cs', '.swift',
}

CONFIG_EXTENSIONS = {
    '.json', '.yaml', '.yml', '.toml',
    '.env', '.env.local', '.env.development', '.env.production',
}

IAC_EXTENSIONS = {'.tf', '.tfvars', '.yaml', '.yml', '.json'}

IAC_FILENAMES = {
    'Dockerfile', 'docker-compose.yml', 'docker-compose.yaml', '.dockerignore',
    'Containerfile', 'kustomization.yaml', 'kustomization.yml',
}

# Well-known MCP config artifacts (presence => provenance review; targeted by
# scan_mcp_agentic and detect_project_types).
MCP_CONFIG_FILENAMES = {'mcp.json', '.mcp.json', 'claude_desktop_config.json'}

# MCP scan prune set: .vscode is in SKIP_DIRS for noise reasons, but it is the
# canonical home of mcp.json / settings.json auto-approve keys — the MCP scanner
# must descend into it (filename-targeted, so traversal stays cheap).
MCP_SCAN_PRUNE = SKIP_DIRS - {'.vscode'}

# Self-exclusion: skip the scanner's ENTIRE skill directory (scripts + tests +
# fixtures that intentionally contain "bad" patterns as regression evidence).
# __file__ = .../security-audit/scripts/audit/config.py
# .parent.parent.parent = .../security-audit/ (skill root)
SELF_DIR = str(Path(__file__).resolve().parent.parent.parent)

# Max file size to scan (15MB default). Minified production bundles
# (vendor.js, bundle.js) can be 10-25MB; 5MB skipped too many of them.
# Mutable so CLI can override via --max-size (see run_audit.py).
MAX_FILE_SIZE = 15 * 1024 * 1024

# ReDoS guard: lines longer than this are skipped during pattern scanning.
# Minified JS lines regularly exceed 100k chars and trigger catastrophic backtracking
# on some patterns. Real source code lines almost never exceed 4k chars.
MAX_LINE_LENGTH = 4000
