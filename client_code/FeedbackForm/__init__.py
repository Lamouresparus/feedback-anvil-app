from ._anvil_designer import FeedbackFormTemplate
from anvil import *
import anvil.server


class FeedbackForm(FeedbackFormTemplate):
    def __init__(self, **properties):
        self.init_components(**properties)

        # Set up feedback type dropdown options
        self.feedback_type_dropdown.items = [
            ("Bug Report", "bug"),
            ("Feature Request", "feature_request"),
            ("Comment", "comment")
        ]
        self.feedback_type_dropdown.selected_value = "comment"

    def submit_button_click(self, **event_args):
        """Called when the submit button is clicked"""
        # Validate required fields
        if not self.name_textbox.text:
            alert("Please enter your name.")
            return

        if not self.email_textbox.text:
            alert("Please enter your email address.")
            return

        if not self.message_textarea.text:
            alert("Please enter your feedback message.")
            return

        # Basic email validation
        if "@" not in self.email_textbox.text or "." not in self.email_textbox.text:
            alert("Please enter a valid email address.")
            return

        # Collect form data
        feedback_data = {
            "name": self.name_textbox.text,
            "email": self.email_textbox.text,
            "feedback_type": self.feedback_type_dropdown.selected_value,
            "message": self.message_textarea.text
        }

        # Submit feedback via server function
        try:
            anvil.server.call("submit_feedback", feedback_data)

            # Show success message
            alert("Thank you for your feedback! We've received your submission.")

            # Clear the form
            self.name_textbox.text = ""
            self.email_textbox.text = ""
            self.feedback_type_dropdown.selected_value = "comment"
            self.message_textarea.text = ""

        except Exception as e:
            alert(f"Sorry, there was an error submitting your feedback. Please try again.")
