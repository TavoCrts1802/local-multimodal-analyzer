import base64
import os

from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama

def encode_image(image_path):
    """Read an image file and return its Base64-encoded string."""
    with open(image_path, "rb") as image_file:
        image_bytes = image_file.read()
        base64_bytes = base64.b64encode(image_bytes)
        return base64_bytes.decode("utf-8")


def analyze_image(image_path, question):
    """Analyze an image using the local LLaVA model and answer a question."""
    base64_image = encode_image(image_path)
    llm = ChatOllama(model="llava", temperature=0)
    message = HumanMessage(
        content=[
            {"type": "text", "text": question},
            {
                "type": "image_url",
                "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}
            },
        ]
    )
    response = llm.invoke([message])
    return response.content


def run_analyzer():
    """Run the interactive terminal loop to analyze local images."""
    print("=== Local Multimodal Image Analyzer (LLaVA) ===")
    print("Type 'exit' to quit.")
    while True:
        image_path = input("\nImage path (or 'exit'): ").strip().strip('"')
        if image_path.lower() == "exit":
            print("Goodbye!")
            break
        if not os.path.exists(image_path):
            print("File not found. Please check the filename.")
            continue
        print(f"Loaded Successfully: {image_path} (type 'change' for a new image or 'exit' to quit)")
        while True:
            question = input("What would you like to ask about this image? "
                             "(or type 'change' to choose a new image): ").strip()
            if question.lower() == "change":
                break
            if question.lower() == "exit":
                print("Goodbye!")
                return
            print("\nAnalyzing image locally...")
            answer = analyze_image(image_path, question)
            print(f"\nLLaVA: {answer}\n")


if __name__ == "__main__":
    run_analyzer()
