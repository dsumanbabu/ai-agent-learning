def research_assistant(topic):

    if not topic.strip():

        return "Please enter a research topic."

    return f"Research request accepted: {topic}"


def main():

    topic = input("Enter research topic: ")

    result = research_assistant(topic)

    print(result)


main()