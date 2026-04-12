from langgraph_flow.graph import build_graph


def get_user_input():
    print("\n🚀 Code Translator\n")

    source_language = input("Enter source language (python/java/c/javascript): ").strip().lower()
    target_language = input("Enter target language (python/java/c/javascript): ").strip().lower()

    print("\nEnter your code (press ENTER twice to finish):")

    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)

    source_code = "\n".join(lines)

    return source_language, target_language, source_code


def run():
    app = build_graph()

    # 🧠 Take user input
    source_language, target_language, source_code = get_user_input()

    state = {
        "source_code": source_code,
        "source_language": source_language,
        "target_language": target_language
    }

    result = app.invoke(state)

    print("\n" + "="*50)
    print("✅ GENERATED CODE:\n")
    print(result.get("generated_code", "❌ Error"))

    print("\n✅ VALIDATION RESULT:\n")
    print(result.get("validation_result", "❌ Missing"))
    print("="*50 + "\n")


if __name__ == "__main__":
    run()