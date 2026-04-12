from langgraph_flow.graph import build_graph


def run():
    app = build_graph()

    state = {
        "source_code": "for i in range(3): print(i)",
        "source_language": "python",
        "target_language": "java"
    }

    result = app.invoke(state)

    print("\n🔍 FULL RESULT STATE:\n")
    print(result)

    print("\n✅ FINAL GENERATED CODE:\n")
    print(result.get("generated_code", "❌ Missing"))

    print("\n✅ VALIDATION RESULT:\n")
    print(result.get("validation_result", "❌ Missing"))


if __name__ == "__main__":
    run()