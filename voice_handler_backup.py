# existing code where response is printed:
if text:
    print(f"You said: {text}")
    try:
        response = get_gemini_response(text)
        print(f"JARRY: {response}")
    except Exception as e:
        print(f"Error getting response: {e}")
