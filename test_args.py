import argparse
from clearml import Task

def main():
    parser = argparse.ArgumentParser(description="Test ClearML argument parsing")
    parser.add_argument("--arg1", type=str, default="default_value", help="Argument 1")
    parser.add_argument("--arg2", type=int, default=42, help="Argument 2")
    args = parser.parse_args()

    # Connect to ClearML and create a task
    task = Task.init(project_name="Test Project", task_name="Test Args Parsing", )
    # task = Task.create(project_name="Test Project", task_name="Test Args Parsing", argparse_args=[("arg1", args.arg1), ("arg2", args.arg2)])

    # # Log the arguments to ClearML
    task.connect(args)

    print(f"Argument 1: {args.arg1}")
    print(f"Argument 2: {args.arg2}")


if __name__ == "__main__":
    main()
