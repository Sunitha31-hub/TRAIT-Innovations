
import re
class SupportBot:
    def __init__(self):
        self.responses = {
            "greeting": (
                ["hello", "hi", "hey"],
                "Hello! Welcome to Aurellia Grand. How can I help you?"
            ),

            "delivery": (
                ["delivery", "shipping", "when will my order arrive"],
                "Delivery usually takes 3-5 working days."
            ),

            "payment": (
                ["payment", "pay", "cash on delivery", "online payment"],
                "We accept online payments and Cash on Delivery."
            ),

            "return": (
                ["return", "refund", "exchange"],
                "We offer a 30-day return policy. Please contact customer support for assistance."
            ),

            "order": (
                ["order", "tracking", "track my order"],
                "Please visit the Track Order section to check your order status."
            ),

            "complaint": (
                ["complaint", "problem", "issue"],
                "Sorry for the inconvenience. Please visit Register Complaint to submit your complaint."
            ),

            "feedback": (
                ["feedback", "rating", "review"],
                "We value your feedback! Please visit the Feedback section."
            ),

            "thanks": (
                ["thank", "thanks"],
                "You're welcome! Thank you for choosing Aurellia Grand."
            )
        }
    def match_reply(self, message):
        msg = message.lower().strip()
        for intent, (keywords, response) in self.responses.items():
            for keyword in keywords:
                if re.search(r"\b" + re.escape(keyword) + r"\b", msg):
                    return response
        return (
            "I'm sorry, I couldn't understand your question. "
            "Please rephrase it or contact our customer support team."
        )
