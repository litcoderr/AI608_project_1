import papermill as pm
from pathlib import Path

NOTEBOOK = Path(__file__).parent / "AI608_VAR_20267048.ipynb"
OUTPUT = NOTEBOOK.with_name("AI608_VAR_20267048_output.ipynb")


def main():
    pm.execute_notebook(str(NOTEBOOK), str(OUTPUT))
    print(f"Executed notebook saved to {OUTPUT}")


if __name__ == "__main__":
    main()
