# chat_logic.py

def get_response(message: str) -> str:
    """
    پاسخ ساده به پیام‌های فارسی (سلام و احوالپرسی)
    """
    message = message.strip().lower()
    
    greetings = ["سلام", "درود", "سلام علیکم", "سلام!"]
    inquiries = ["حالت چطوره", "چطوری", "حالت خوبه؟", "حالتون چطوره؟"]
    
    if any(word in message for word in greetings):
        return "سلام! خوش آمدید 😊"
    elif any(word in message for word in inquiries):
        return "حالم خوبه، مرسی! شما چطورید؟"
    elif message == "":
        return "لطفاً چیزی بنویسید."
    else:
        return "متأسفم، من فقط می‌توانم به سلام و احوالپرسی پاسخ بدهم."
