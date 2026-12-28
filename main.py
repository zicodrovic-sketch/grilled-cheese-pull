"""One-line grilled cheese recipe entry for make.fun."""
import os

def main():
    line = "Butter 8g per side of 40g sourdough, add 60g grated cheddar + 30g mozzarella, toast 3 min/side on low, rest 1 min: crisp shell, molten pull."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()