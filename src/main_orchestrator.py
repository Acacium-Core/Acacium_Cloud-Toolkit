import argparse
import importlib
import os

def load_module(module_name):
    """Dynamically loads a module."""
    try:
        module = importlib.import_module(f"src.{module_name}")
        return module
    except ImportError:
        print(f"Error: Module '{module_name}' not found.")
        return None

def main():
    parser = argparse.ArgumentParser(description="Acacium Cloud Security Assessment & Exploitation Toolkit Orchestrator")
    parser.add_argument("module", help="Name of the module to execute (e.g., cloud_enum, misconfig_checker, cred_harvester)")
    parser.add_argument("--args", nargs=argparse.REMAINDER, help="Arguments to pass to the module")
    args = parser.parse_args()

    module = load_module(args.module)
    if module and hasattr(module, 'run'):
        print(f"Executing module: {args.module}")
        module.run(args.args)
    else:
        print(f"Module '{args.module}' does not have a 'run' function or could not be loaded.")

if __name__ == "__main__":
    main()
