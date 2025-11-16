from gemini_handler import get_gemini_response

def test_gemini():
    prompt = "Hello from JARRY!"
    print("Sending request…")
    reply = get_gemini_response(prompt)
    print("Response:", reply)

if __name__ == "__main__":
    test_gemini()
