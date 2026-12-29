import os
import json

TEXT = "We locked ourselves in because the kitchen counter is cold and we miss the warmth of your coat."

def main():
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    
    content = TEXT + chr(10)
    
    # line containing exactly this test
    result = 1 <= len(content) <= 200 and content.strip()
    if not result:
        raise ValueError("Validation failed")
        
    output_path = os.path.join(output_dir, 'entry.txt')
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(content)
        
    if output_dir != '/output':
        try:
            with open('/output/entry.txt', 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception:
            pass
            
    print(output_path)
    print(len(content))

if __name__ == '__main__':
    main()