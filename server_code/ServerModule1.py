import anvil.server
import anvil.email

# IMPORTANT: Replace this with your actual email address
RECIPIENT_EMAIL = "your-email@example.com"


@anvil.server.callable
def submit_feedback(feedback_data):
    """
    Receives feedback data from the client and sends it via email.

    Args:
        feedback_data: dict containing name, email, feedback_type, and message
    """
    name = feedback_data.get("name", "Unknown")
    email = feedback_data.get("email", "No email provided")
    feedback_type = feedback_data.get("feedback_type", "comment")
    message = feedback_data.get("message", "No message provided")

    # Format feedback type for display
    feedback_type_labels = {
        "bug": "Bug Report",
        "feature_request": "Feature Request",
        "comment": "Comment"
    }
    feedback_type_display = feedback_type_labels.get(feedback_type, feedback_type)

    # Compose the email
    subject = f"New Feedback: {feedback_type_display} from {name}"

    html_body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
        <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
            <h2 style="color: #2196F3; border-bottom: 2px solid #2196F3; padding-bottom: 10px;">
                New Feedback Received
            </h2>

            <table style="width: 100%; border-collapse: collapse; margin-top: 20px;">
                <tr>
                    <td style="padding: 10px; border-bottom: 1px solid #eee; font-weight: bold; width: 150px;">
                        Name:
                    </td>
                    <td style="padding: 10px; border-bottom: 1px solid #eee;">
                        {name}
                    </td>
                </tr>
                <tr>
                    <td style="padding: 10px; border-bottom: 1px solid #eee; font-weight: bold;">
                        Email:
                    </td>
                    <td style="padding: 10px; border-bottom: 1px solid #eee;">
                        <a href="mailto:{email}">{email}</a>
                    </td>
                </tr>
                <tr>
                    <td style="padding: 10px; border-bottom: 1px solid #eee; font-weight: bold;">
                        Feedback Type:
                    </td>
                    <td style="padding: 10px; border-bottom: 1px solid #eee;">
                        {feedback_type_display}
                    </td>
                </tr>
            </table>

            <div style="margin-top: 20px;">
                <h3 style="color: #666;">Message:</h3>
                <div style="background: #f9f9f9; padding: 15px; border-radius: 5px; border-left: 4px solid #2196F3;">
                    {message.replace(chr(10), '<br>')}
                </div>
            </div>

            <p style="margin-top: 30px; font-size: 12px; color: #999;">
                This feedback was submitted through your Anvil Feedback App.
            </p>
        </div>
    </body>
    </html>
    """

    text_body = f"""
New Feedback Received
=====================

Name: {name}
Email: {email}
Feedback Type: {feedback_type_display}

Message:
{message}

---
This feedback was submitted through your Anvil Feedback App.
    """

    # Send the email
    anvil.email.send(
        to=RECIPIENT_EMAIL,
        subject=subject,
        html=html_body,
        text=text_body
    )

    return True
