# 1. file_read_write.py

# Ask for the file to read
filename = input("File to read: ").strip()

# Read the whole file
with open(filename, "r", encoding="utf-8") as f:
    data = f.read()

# --- simple modification: make everything uppercase ---
modified = data.upper()

# Write to a new file "<original>.modified"
outname = filename + ".modified"
with open(outname, "w", encoding="utf-8") as f:
    f.write(modified)

print("Wrote modified file to:", outname)


# 2. error_handling_basic.py

filename = input("File to read: ").strip()

try:
    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()
    print("✅ File read successfully.")
except FileNotFoundError:
    print("❌ Error: That file does not exist.")
except PermissionError:
    print("❌ Error: You don't have permission to read that file.")
except IsADirectoryError:
    print("❌ Error: That path is a folder, not a file.")
except UnicodeDecodeError:
    print("❌ Error: Could not decode the file as UTF-8 text.")
except OSError as e:
    print("❌ OS error:", e)

