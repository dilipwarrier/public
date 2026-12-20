# Public repository recipes

# Default: list available recipes
default:
    @just --list

# Check required uv tools
setup:
    @command -v uv >/dev/null || { echo "uv must be installed" >&2; exit 1; }
    @tools="$(uv tool list)" || exit 1; for cmd in lint_Org_files validate_external_interfaces; do \
        printf '%s\n' "$tools" | grep -qx -- "- $cmd" && command -v "$cmd" >/dev/null || \
            { echo "$cmd must be installed as a uv tool and available on PATH" >&2; exit 1; }; \
    done

# Check Org file style
check: setup
    @echo "=== Checking Org files ==="
    lint_Org_files -p .

# Auto-fix Org file style issues where possible
fix: setup
    lint_Org_files -p . --fix

# Run all tests
test: check
    @echo "Validating external file interfaces..."
    validate_external_interfaces --root .
