# from django.shortcuts import render
# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt
# import json
# import os
# import google.generativeai as genai

# # Configure Gemini
# genai.configure(api_key=os.getenv("GOOGLE_GEMINI_KEY"))
# # model = genai.GenerativeModel("gemini-pro")
# model = genai.GenerativeModel('models/gemini-2.5-pro')

# # Create persistent chat session
# chat_session = model.start_chat(history=[])

# def chatbot_page(request):
#     return render(request, "chatapp/chat.html")

# @csrf_exempt  # for testing; can be replaced with proper CSRF handling
# def ask_gemini(request):
#     if request.method == "POST":
#         try:
#             data = json.loads(request.body.decode("utf-8"))
#             user_input = data.get("message", "").strip()
#             print("User message:", user_input)

#             if not user_input:
#                 return JsonResponse({"reply": "Please provide a query."})

#             response = chat_session.send_message(user_input)
#             return JsonResponse({"reply": response.text})

#         except Exception as e:
#             print("Error:", e)
#             return JsonResponse({"reply": f"Error: {str(e)}"})
#     return JsonResponse({"reply": "Invalid request method."})


from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
import os
import google.generativeai as genai

# ✅ Configure Gemini API key
genai.configure(api_key=os.getenv("GOOGLE_GEMINI_KEY"))

# ✅ Use the correct working model
model = genai.GenerativeModel('models/gemini-2.5-pro')

# ✅ Start a persistent chat session
chat_session = model.start_chat(history=[])


def chatbot_page(request):
    return render(request, "chatapp/chat.html")


@csrf_exempt  # ⚠️ For testing only — remove in production
def ask_gemini(request):
    if request.method == "POST":
        try:
            # Parse user message
            data = json.loads(request.body.decode("utf-8"))
            user_input = data.get("message", "").strip()
            print("User message:", user_input)

            if not user_input:
                return JsonResponse({"reply": "Please provide a query."})

            # Send message to Gemini
            try:
                response = chat_session.send_message(user_input)
                return JsonResponse({"reply": response.text})
            except Exception as genai_error:
                print("Gemini error:", genai_error)
                return JsonResponse({"reply": f"Gemini Error: {str(genai_error)}"})

        except Exception as e:
            print("Error:", e)
            return JsonResponse({"reply": f"Server Error: {str(e)}"})

    return JsonResponse({"reply": "Invalid request method."})
