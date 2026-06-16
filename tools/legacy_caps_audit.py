import os
import sys

def main():
    violations = []
    # Walk the repository
    for root, dirs, files in os.walk('.'):
        # Skip hidden and build dirs
        if '.git' in root or 'node_modules' in root or 'diagnostic' in root or 'dist' in root or 'target' in root:
            continue
        for file in files:
            # Skip this script itself
            if file == 'legacy_caps_audit.py' or file.endswith('.tsbuildinfo'):
                continue
            
            path = os.path.join(root, file)
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    content = f.read()
            except Exception:
                continue
                
            # If the file contains 'legacy' (case-insensitive)
            if 'legacy' in content.lower():
                # It must contain 'LEGACY' in all caps
                if 'LEGACY' not in content:
                    violations.append(path)

    if violations:
        print("Violations found:")
        for v in violations:
            print(v)
        sys.exit(1)
    else:
        print("All good!")
        sys.exit(0)

if __name__ == '__main__':
    main()
