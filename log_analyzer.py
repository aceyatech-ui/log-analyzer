import os

# folder to scan
folder_path = "."

suspicious_words = ["error", "failed", "unauthorized", "attack", "denied"]

print("Scanning for suspicious files...\n")

for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    if os.path.isdir(file_path):
        continue

    size = os.path.getsize(file_path)

    print(f"Checking: {file} | Size: {size} bytes")

    if size > 500 * 1024:
        print("⚠️ Large file detected")

    # check file extension
    if file.endswith((".log", ".txt")):
        try:
            with open(file_path, "r", errors="ignore") as f:
                content = f.read().lower()

                for word in suspicious_words:
                    if word in content:
                        print(f"🚨 Suspicious keyword found: {word}")

        except:
            print("Could not read file")

    print("-" * 30)