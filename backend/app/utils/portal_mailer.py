"""Send portal invite email to patient."""
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


def send_portal_invite(to_email: str, patient_name: str, temp_password: str, app_url: str = None) -> tuple[bool, str]:
    """Email the patient their portal login credentials."""
    smtp_host  = os.getenv("SMTP_HOST",  "smtp.gmail.com")
    smtp_port  = int(os.getenv("SMTP_PORT",  "587"))
    smtp_user  = os.getenv("SMTP_USER",  "")
    smtp_pass  = os.getenv("SMTP_PASS",  "")
    from_email = os.getenv("SMTP_FROM",  smtp_user)
    login_url  = app_url or "http://localhost:8080"

    if not smtp_user or not smtp_pass:
        print(f"\n{'='*50}")
        print(f"  DEV MODE — Portal invite for {to_email}")
        print(f"  Name: {patient_name}")
        print(f"  Password: {temp_password}")
        print(f"{'='*50}\n")
        return True, "Invite sent (dev mode — check console)."

    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = "Your Periodontal Recall AI Patient Portal Access"
        msg["From"]    = f"Periodontal Recall AI <{from_email}>"
        msg["To"]      = to_email

        html = f"""
        <!DOCTYPE html>
        <html>
        <body style="font-family: Arial, sans-serif; background:#f5f7ff; margin:0; padding:20px;">
          <div style="max-width:480px; margin:auto; background:#fff;
                      border-radius:16px; overflow:hidden;
                      box-shadow:0 4px 24px rgba(26,35,126,0.10);">
            <!-- Header -->
            <div style="background:linear-gradient(135deg,#1a237e,#3949ab,#00bcd4);
                        padding:32px 24px; text-align:center;">
              <div style="font-size:40px; margin-bottom:12px;">🦷</div>
              <h1 style="color:#fff; margin:0; font-size:22px; font-weight:700;">
                Periodontal Recall AI
              </h1>
              <p style="color:rgba(255,255,255,0.8); margin:4px 0 0; font-size:13px;">
                Your Patient Portal is Ready
              </p>
            </div>
            <!-- Body -->
            <div style="padding:32px 24px;">
              <p style="color:#0d1b4b; font-size:15px; margin:0 0 8px;">
                Hello {patient_name},
              </p>
              <p style="color:#5c6bc0; font-size:14px; line-height:1.6;">
                Your dentist has shared your dental assessment results on the
                <strong>Periodontal Recall AI</strong> portal. You can now log in
                to view your diagnosis, recommendations, and upcoming recall appointments.
              </p>

              <!-- Credentials Box -->
              <div style="margin:24px 0; background:#f5f7ff; border:2px solid #e8eaf6;
                          border-radius:14px; padding:20px;">
                <p style="margin:0 0 14px; color:#9fa8da; font-size:12px;
                           letter-spacing:2px; text-transform:uppercase; font-weight:600;">
                  Your Login Credentials
                </p>
                <table style="width:100%; border-collapse:collapse;">
                  <tr>
                    <td style="color:#9fa8da; font-size:12px; padding:6px 0; width:90px;">Email</td>
                    <td style="color:#1a237e; font-size:14px; font-weight:700;">{to_email}</td>
                  </tr>
                  <tr>
                    <td style="color:#9fa8da; font-size:12px; padding:6px 0;">Password</td>
                    <td style="color:#1a237e; font-size:22px; font-weight:900;
                               letter-spacing:6px;">{temp_password}</td>
                  </tr>
                </table>
              </div>

              <!-- CTA Button -->
              <div style="text-align:center; margin:24px 0;">
                <a href="{login_url}" style="background:linear-gradient(135deg,#3949ab,#1a237e);
                   color:#fff; padding:14px 36px; border-radius:30px; text-decoration:none;
                   font-size:15px; font-weight:700; display:inline-block;">
                  Open Patient Portal →
                </a>
              </div>

              <p style="color:#9fa8da; font-size:12px; text-align:center; line-height:1.6;">
                We recommend changing your password after your first login.<br>
                If you have any questions, contact your dental clinic.
              </p>
            </div>
            <!-- Footer -->
            <div style="background:#f5f7ff; padding:16px 24px; text-align:center;">
              <p style="color:#9fa8da; font-size:11px; margin:0;">
                © 2026 Periodontal Recall AI · Secure Medical Platform
              </p>
            </div>
          </div>
        </body>
        </html>
        """

        plain = f"""
Periodontal Recall AI — Patient Portal Access

Hello {patient_name},

Your dentist has set up your patient portal account.

Login at: {login_url}

Email:    {to_email}
Password: {temp_password}

We recommend changing your password after first login.

— Periodontal Recall AI Team
        """.strip()

        msg.attach(MIMEText(html,  "html"))
        msg.attach(MIMEText(plain, "plain"))

        with smtplib.SMTP(smtp_host, smtp_port, timeout=15) as server:
            server.ehlo()
            server.starttls()
            server.login(smtp_user, smtp_pass)
            server.sendmail(from_email, to_email, msg.as_string())

        return True, "Portal invite emailed to patient."

    except Exception as e:
        print(f"Portal invite email error: {e}")
        return False, f"Account created but email failed: {str(e)}"
