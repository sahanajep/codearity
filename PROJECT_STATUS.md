# Codearity - Project Status

## Completed

- Local project and GitHub setup
- Python AST parsing
- Function discovery
- Function parameter extraction
- Source line extraction
- Reusable analysis engine
- Interactive command-line interface
- Initial automated tests

## Current Capabilities

- Analyze Python source files without executing them
- Identify regular function definitions
- Extract function names and parameters
- Identify starting and ending source lines
- Return structured analysis results

## Next Tasks

- Class discovery
- Import and dependency extraction
- Function call analysis
- Cross-file relationships
- GitHub repository import

## Engineering Decisions

- Keep the analysis engine independent of AI.
- Use static analysis rather than executing source code.
- Separate analysis logic from user interaction.
- Use automated tests to prevent regressions.

## Known Limitations

- Python support only
- Single-file analysis
- Limited parameter types
- No dependency or execution graphs yet
