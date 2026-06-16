from pathlib import Path
env_path = Path(__file__).resolve().parent / '.env'

print("Does .env exist?", env_path.exists())
if env_path.exists():
    print("File contents (Do not share your actual key!):")
    print(repr(env_path.read_text()))