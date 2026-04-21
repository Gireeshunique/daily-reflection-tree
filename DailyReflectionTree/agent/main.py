import json

def load_tree():
    with open("../tree/reflection-tree.json", encoding="utf-8") as f:
        return json.load(f)


def get_valid_input(options):
    while True:
        user_input = input("Choose option: ").strip()

        # Case 1: Number input
        if user_input.isdigit():
            choice = int(user_input) - 1
            if 0 <= choice < len(options):
                return options[choice]
            else:
                print("❌ Invalid number. Try again.")

        # Case 2: Text input (case-insensitive)
        for opt in options:
            if user_input.lower() == opt.lower():
                return opt

        print("❌ Invalid input. Enter option number or exact text.")

def run():
    tree = load_tree()
    current = "START"

    while True:
        node = tree[current]
        print("\n" + node["text"])

        if node["type"] == "end":
            break

        elif node["type"] == "question":
            options = node["options"]

            for i, opt in enumerate(options, 1):
                print(f"{i}. {opt}")

            answer = get_valid_input(options)

            next_node = node["next"]

            # Decision handling
            if tree[next_node]["type"] == "decision":
                current = tree[next_node]["rules"][answer]
            else:
                current = next_node

        else:
            current = node.get("next")

if __name__ == "__main__":
    run()