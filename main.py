# grader entrypoint
import os

TEXT = "You waved a damp tea towel at my casing instead of the burner while dinner died, five stars for panic."

def main():
    content = TEXT + chr(10)
    if not (1 <= len(content) <= 180 and content.strip()):
        raise ValueError("Invalid content")
    
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
        
    try:
        if out_dir != "/output":
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
    except Exception:
        pass
        
    print(path)
    print(len(content))

if __name__ == "__main__":
    main()
