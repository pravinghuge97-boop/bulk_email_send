# import re
# import os
# import time
# import smtplib
# import pandas as pd
# import streamlit as st
# from email.message import EmailMessage
# import tempfile

# # =========================
# # CONFIGURATION
# # =========================
# SMTP_SERVER = "smtp.gmail.com"
# SMTP_PORT = 587
# EMAIL_REGEX = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

# # Multiple Templates
# TEMPLATES = {
#     "Welcome Template": """
# Hello {Name},

# Welcome to our program! We are excited to have you on board.
# Here are the next steps...

# Best regards,
# Your Team
# """,
#     "Course Update": """
# Dear {Name},

# New course materials have been uploaded.
# Please check your dashboard.

# Thank you,
# Education Team
# """,
#     "Industry Partnership": """
# Dear {Name},

# We would like to explore collaboration opportunities with your organization.

# Looking forward to discussing further.

# Best regards,
# Business Development Team
# """,
#     "Event Invitation": """
# Hello {Name},

# You are invited to our upcoming webinar/event on [Topic].

# Date: [Date]
# Time: [Time]

# Register here: [Link]

# Warm regards,
# Events Team
# """,
#     "Newsletter": """
# Hi {Name},

# Here's your monthly update with the latest news and opportunities.

# [Content here]

# Unsubscribe: Reply with "UNSUBSCRIBE"

# Best,
# Your Company
# """
# }

# # =========================
# # FUNCTIONS
# # =========================
# def extract_emails_from_excel(file):
#     df = pd.read_excel(file, dtype=str)
#     df = df.dropna(subset=['Email'])
#     df['Email'] = df['Email'].str.strip()
    
#     emails = {"Student": set(), "Industry Client": set()}
    
#     for _, row in df.iterrows():
#         email = row.get('Email')
#         category = str(row.get('Category', '')).strip()
        
#         if re.match(EMAIL_REGEX, email):
#             if category in ["Student", "student", "STUDENT"]:
#                 emails["Student"].add(email)
#             elif category in ["Industry Client", "industry client", "Client", "client", "INDUSTRY CLIENT"]:
#                 emails["Industry Client"].add(email)
#             else:
#                 # Default fallback
#                 emails["Student"].add(email)  # or create 'Uncategorized'
    
#     return emails

# def send_email(server, from_email, to_email, subject, body, attachment_path=None):
#     msg = EmailMessage()
#     msg["From"] = from_email
#     msg["To"] = to_email
#     msg["Subject"] = subject
#     msg.set_content(body)
    
#     if attachment_path:
#         with open(attachment_path, "rb") as f:
#             file_data = f.read()
#             file_name = os.path.basename(attachment_path)
#         msg.add_attachment(file_data, maintype='application', subtype='octet-stream', filename=file_name)
    
#     server.send_message(msg)

# # =========================
# # STREAMLIT UI
# # =========================
# st.set_page_config(page_title="Bulk Email Sender", layout="centered")
# st.title("📧 Bulk Email Sender")
# st.markdown("Send customized emails to **Students** and **Industry Clients**")

# # Sidebar for SMTP Settings
# st.sidebar.header("SMTP Settings")
# from_email = st.sidebar.text_input("From Email (Gmail)", value="your_email@gmail.com")
# app_password = st.sidebar.text_input("Gmail App Password", type="password")
# delay = st.sidebar.slider("Delay between emails (seconds)", 1, 10, 3)

# # Main Tabs
# tab1, tab2, tab3 = st.tabs(["📧 Templates & Send", "📊 Upload Emails", "✍️ Add Manually"])

# emails = {"Student": set(), "Industry Client": set()}

# with tab2:  # Upload Excel
#     st.header("Upload Excel File")
#     st.info("Excel must have columns: **Email** and **Category** (values: 'Student' or 'Industry Client')")
#     uploaded_file = st.file_uploader("Choose Excel file (.xlsx or .xls)", type=["xlsx", "xls"])
    
#     if uploaded_file:
#         with st.spinner("Extracting emails..."):
#             extracted = extract_emails_from_excel(uploaded_file)
#             emails["Student"].update(extracted["Student"])
#             emails["Industry Client"].update(extracted["Industry Client"])
        
#         st.success(f"Extracted:")
#         st.write(f"👨‍🎓 Students: {len(emails['Student'])}")
#         st.write(f"💼 Industry Clients: {len(emails['Industry Client'])}")

# with tab3:  # Manual Add
#     st.header("Add Emails Manually")
#     manual_input = st.text_area("Enter emails (one per line)")
#     manual_category = st.selectbox("Select Category", ["Student", "Industry Client"], key="manual_cat")
    
#     if st.button("Add Manual Emails"):
#         lines = [line.strip() for line in manual_input.split("\n") if line.strip()]
#         valid_emails = [e for e in lines if re.match(EMAIL_REGEX, e)]
#         emails[manual_category].update(valid_emails)
#         st.success(f"Added {len(valid_emails)} valid emails to **{manual_category}**")

# # Display current counts
# st.sidebar.markdown("---")
# st.sidebar.subheader("Current Recipients")
# st.sidebar.write(f"👨‍🎓 Students: {len(emails['Student'])}")
# st.sidebar.write(f"💼 Industry Clients: {len(emails['Industry Client'])}")
# st.sidebar.write(f"**Total:** {len(emails['Student']) + len(emails['Industry Client'])}")

# with tab1:  # Templates & Send
#     st.header("Email Templates & Sending")
    
#     # Attachment
#     uploaded_attachment = st.file_uploader("Attach a file (PDF, DOC, etc.)", type=["pdf", "docx", "jpg", "png"])
#     temp_attachment_path = None
#     if uploaded_attachment:
#         tfile = tempfile.NamedTemporaryFile(delete=False)
#         tfile.write(uploaded_attachment.getvalue())
#         temp_attachment_path = tfile.name
#         tfile.close()
#         st.success(f"Attached: {uploaded_attachment.name}")

#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.subheader("👨‍🎓 For Students")
#         student_template_name = st.selectbox("Select Template for Students", list(TEMPLATES.keys()), key="student_temp")
#         student_subject = st.text_input("Subject for Students", value="Welcome to Our Program!", key="sub_stu")
#         student_body = st.text_area("Email Body (Student)", value=TEMPLATES[student_template_name], height=300, key="body_stu")
        
#         send_to_students = st.checkbox("Send to Students", value=True, key="send_stu")

#     with col2:
#         st.subheader("💼 For Industry Clients")
#         client_template_name = st.selectbox("Select Template for Industry Clients", list(TEMPLATES.keys()), key="client_temp")
#         client_subject = st.text_input("Subject for Industry Clients", value="Partnership Opportunity", key="sub_cli")
#         client_body = st.text_area("Email Body (Client)", value=TEMPLATES[client_template_name], height=300, key="body_cli")
        
#         send_to_clients = st.checkbox("Send to Industry Clients", value=True, key="send_cli")

#     # Final Send Button
#     if st.button("🚀 SEND ALL EMAILS", type="primary"):
#         if not from_email or not app_password:
#             st.error("Please fill in SMTP credentials in the sidebar.")
#         elif (not send_to_students or len(emails["Student"]) == 0) and (not send_to_clients or len(emails["Industry Client"]) == 0):
#             st.error("No recipients selected or no emails loaded.")
#         else:
#             total = (len(emails["Student"]) if send_to_students else 0) + (len(emails["Industry Client"]) if send_to_clients else 0)
#             st.info(f"Preparing to send {total} emails...")

#             progress_bar = st.progress(0)
#             status_text = st.empty()
#             success_count = 0
#             fail_count = 0

#             try:
#                 with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
#                     server.starttls()
#                     server.login(from_email, app_password)

#                     all_recipients = []
#                     if send_to_students:
#                         for email in emails["Student"]:
#                             all_recipients.append((email, student_subject, student_body))
#                     if send_to_clients:
#                         for email in emails["Industry Client"]:
#                             all_recipients.append((email, client_subject, client_body))

#                     for idx, (to_email, subject, body) in enumerate(all_recipients):
#                         try:
#                             send_email(server, from_email, to_email, subject, body, temp_attachment_path)
#                             success_count += 1
#                         except Exception as e:
#                             st.error(f"Failed: {to_email} → {e}")
#                             fail_count += 1
                        
#                         progress_bar.progress((idx + 1) / len(all_recipients))
#                         status_text.text(f"Sent: {success_count} | Failed: {fail_count} | Current: {to_email}")
#                         time.sleep(delay)

#                 st.success(f"🎉 Completed! Sent: {success_count}, Failed: {fail_count}")

#             except Exception as e:
#                 st.error(f"SMTP Login Failed: {e}")
            
#             # Cleanup temp file
#             if temp_attachment_path and os.path.exists(temp_attachment_path):
#                 os.unlink(temp_attachment_path)

# st.caption("Note: Use Gmail App Password (not your regular password). Enable 2FA first.")

# import re
# import os
# import time
# import smtplib
# import pandas as pd
# import streamlit as st
# from email.message import EmailMessage
# import tempfile

# # =========================
# # CONFIG
# # =========================
# SMTP_SERVER = "smtp.gmail.com"
# SMTP_PORT = 587
# EMAIL_REGEX = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

# # =========================
# # EMAIL TEMPLATES
# # =========================
# TEMPLATES = {
#     "Welcome": """Hello {Name},

# Welcome to our program! We are excited to have you on board.

# Best regards,
# Team""",

#     "Course Update": """Dear {Name},

# New course materials have been uploaded.
# Please check your dashboard.

# Thanks,
# Education Team""",

#     "Industry Partnership": """Dear {Name},

# We would like to explore collaboration opportunities with your organization.

# Looking forward to your response.

# Regards,
# Business Team""",

#     "Event Invitation": """Hello {Name},

# You are invited to our upcoming event.

# Date: [Date]
# Time: [Time]
# Link: [Registration Link]

# Regards,
# Events Team""",

#     "Newsletter": """Hi {Name},

# Here’s our latest monthly update.

# [Your content here]

# Regards,
# Company"""
# }

# # =========================
# # FUNCTIONS
# # =========================
# def extract_emails(file):
#     df = pd.read_excel(file, dtype=str)
#     df = df.fillna("")
#     valid_rows = []

#     for _, row in df.iterrows():
#         email = row.get("Email", "").strip()
#         name = row.get("Name", "User").strip()
#         category = row.get("Category", "Student").strip()

#         if re.match(EMAIL_REGEX, email):
#             valid_rows.append({
#                 "Email": email,
#                 "Name": name,
#                 "Category": category
#             })

#     return pd.DataFrame(valid_rows)

# def send_email(server, from_email, to_email, subject, body, attachment_path=None):
#     msg = EmailMessage()
#     msg["From"] = from_email
#     msg["To"] = to_email
#     msg["Subject"] = subject
#     msg.set_content(body)

#     if attachment_path:
#         with open(attachment_path, "rb") as f:
#             data = f.read()
#             name = os.path.basename(attachment_path)
#         msg.add_attachment(data, maintype="application", subtype="octet-stream", filename=name)

#     server.send_message(msg)

# # =========================
# # STREAMLIT UI
# # =========================
# st.set_page_config("Bulk Email Sender", layout="wide")
# st.title("📧 Bulk Email Sender")

# # =========================
# # SIDEBAR – SMTP
# # =========================
# st.sidebar.header("SMTP Settings")
# from_email = st.sidebar.text_input("Gmail Address")
# app_password = st.sidebar.text_input("Gmail App Password", type="password")
# delay = st.sidebar.slider("Delay between emails (seconds)", 1, 10, 2)

# # =========================
# # STATE
# # =========================
# if "recipients" not in st.session_state:
#     st.session_state.recipients = pd.DataFrame(columns=["Email", "Name", "Category"])

# # =========================
# # TABS
# # =========================
# tab1, tab2, tab3, tab4 = st.tabs([
#     "👥 Recipients",
#     "✉️ Email Content",
#     "📎 Attachments",
#     "✅ Review & Send"
# ])

# # =========================
# # TAB 1 – RECIPIENTS
# # =========================
# with tab1:
#     st.subheader("Upload Excel File")
#     st.info("Excel must have columns: Email | Name | Category (Student / Industry Client)")

#     uploaded_file = st.file_uploader("Upload Excel", type=["xlsx", "xls"])
#     if uploaded_file:
#         df = extract_emails(uploaded_file)
#         st.session_state.recipients = pd.concat(
#             [st.session_state.recipients, df]
#         ).drop_duplicates("Email")

#         st.success(f"Added {len(df)} recipients")

#     st.subheader("Add Emails Manually")
#     manual_emails = st.text_area("Emails (one per line)")
#     manual_category = st.selectbox("Category", ["Student", "Industry Client"])

#     if st.button("Add Emails"):
#         rows = []
#         for email in manual_emails.splitlines():
#             email = email.strip()
#             if re.match(EMAIL_REGEX, email):
#                 rows.append({"Email": email, "Name": "User", "Category": manual_category})

#         if rows:
#             st.session_state.recipients = pd.concat(
#                 [st.session_state.recipients, pd.DataFrame(rows)]
#             ).drop_duplicates("Email")

#             st.success(f"Added {len(rows)} emails")

#     st.subheader("Recipient Preview")
#     st.dataframe(st.session_state.recipients, use_container_width=True)

# # =========================
# # TAB 2 – EMAIL CONTENT
# # =========================
# with tab2:
#     st.subheader("Email Content")
#     st.info("Select a template → auto-fills content → you can edit freely")

#     template_choice = st.selectbox("Choose Template", TEMPLATES.keys())
#     subject = st.text_input("Email Subject", "Important Update")

#     body = st.text_area(
#         "Email Body",
#         value=TEMPLATES[template_choice],
#         height=350
#     )

#     st.markdown("**Available placeholder:** `{Name}`")

# # =========================
# # TAB 3 – ATTACHMENTS
# # =========================
# with tab3:
#     st.subheader("Attachments")
#     st.info("Attachment will be sent to all selected recipients")

#     attachment = st.file_uploader(
#         "Upload File (PDF, DOCX, Image)",
#         type=["pdf", "docx", "png", "jpg"]
#     )

#     attachment_path = None
#     if attachment:
#         temp = tempfile.NamedTemporaryFile(delete=False)
#         temp.write(attachment.getvalue())
#         attachment_path = temp.name
#         temp.close()
#         st.success(f"Attached: {attachment.name}")

# # =========================
# # TAB 4 – REVIEW & SEND
# # =========================
# with tab4:
#     st.subheader("Review & Send")

#     total = len(st.session_state.recipients)
#     students = len(st.session_state.recipients[
#         st.session_state.recipients["Category"] == "Student"
#     ])
#     clients = total - students

#     st.write(f"👨‍🎓 Students: {students}")
#     st.write(f"💼 Industry Clients: {clients}")
#     st.write(f"📎 Attachment: {attachment.name if attachment else 'None'}")

#     confirm = st.checkbox("I confirm all details are correct")

#     if st.button("🚀 Send Emails", type="primary") and confirm:
#         if not from_email or not app_password:
#             st.error("Please enter SMTP credentials")
#         elif total == 0:
#             st.error("No recipients found")
#         else:
#             progress = st.progress(0)
#             status = st.empty()

#             try:
#                 with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
#                     server.starttls()
#                     server.login(from_email, app_password)

#                     for i, row in st.session_state.recipients.iterrows():
#                         personalized_body = body.replace("{Name}", row["Name"])
#                         send_email(
#                             server,
#                             from_email,
#                             row["Email"],
#                             subject,
#                             personalized_body,
#                             attachment_path
#                         )
#                         progress.progress((i + 1) / total)
#                         status.text(f"Sent to {row['Email']}")
#                         time.sleep(delay)

#                 st.success("🎉 All emails sent successfully!")

#             except Exception as e:
#                 st.error(f"Error: {e}")

#             finally:
#                 if attachment_path and os.path.exists(attachment_path):
#                     os.unlink(attachment_path)

# st.caption("⚠️ Use Gmail App Password (Enable 2FA first)")

import re
import os
import time
import smtplib
import pandas as pd
import streamlit as st
from email.message import EmailMessage
import tempfile

# =========================
# CONFIG
# =========================
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_REGEX = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

# =========================
# EMAIL TEMPLATES
# =========================
TEMPLATES = {
    "Welcome": """Hello {Name},

Welcome to our program! We are excited to have you on board.

Best regards,
Team""",

    "Course Update": """Dear {Name},

New course materials have been uploaded.
Please check your dashboard.

Thanks,
Education Team""",

    "Industry Partnership": """Dear {Name},

We would like to explore collaboration opportunities with your organization.

Looking forward to your response.

Regards,
Business Team""",

    "Event Invitation": """Hello {Name},

You are invited to our upcoming event.

Date: [Date]
Time: [Time]
Link: [Registration Link]

Regards,
Events Team""",

    "Newsletter": """Hi {Name},

Here’s our monthly update.

[Your content here]

Regards,
Company"""
}

# =========================
# FUNCTIONS
# =========================
# def extract_emails(file, category):
#     df = pd.read_excel(file, dtype=str)
#     df = df.fillna("")
#     rows = []

#     for _, row in df.iterrows():
#         email = row.get("Email", "").strip()
#         name = row.get("Name", "User").strip()

#         if re.match(EMAIL_REGEX, email):
#             rows.append({
#                 "Email": email,
#                 "Name": name if name else "User",
#                 "Category": category
#             })

#     return pd.DataFrame(rows)
def extract_emails(file, category):
    filename = file.name.lower()

    try:
        if filename.endswith(".csv"):
            df = pd.read_csv(file, dtype=str)
        elif filename.endswith((".xlsx", ".xls")):
            df = pd.read_excel(file, dtype=str)
        else:
            st.error("Unsupported file format")
            return pd.DataFrame()

    except Exception as e:
        st.error(f"Failed to read file: {e}")
        return pd.DataFrame()

    df = df.fillna("")
    rows = []

    if "Email" not in df.columns:
        st.error("File must contain an 'Email' column")
        return pd.DataFrame()

    if "Name" not in df.columns:
        df["Name"] = "User"

    for _, row in df.iterrows():
        email = str(row["Email"]).strip()
        name = str(row["Name"]).strip()

        if re.match(EMAIL_REGEX, email):
            rows.append({
                "Email": email,
                "Name": name if name else "User",
                "Category": category
            })

    return pd.DataFrame(rows)


def send_email(server, from_email, to_email, subject, body, attachment_path=None):
    msg = EmailMessage()
    msg["From"] = from_email
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.set_content(body)

    if attachment_path:
        with open(attachment_path, "rb") as f:
            data = f.read()
            filename = os.path.basename(attachment_path)
        msg.add_attachment(
            data,
            maintype="application",
            subtype="octet-stream",
            filename=filename
        )

    server.send_message(msg)

# =========================
# STREAMLIT UI
# =========================
st.set_page_config(page_title="Bulk Email Sender", layout="wide")
st.title("📧 Bulk Email Sender")

# =========================
# SIDEBAR – SMTP
# =========================
st.sidebar.header("SMTP Settings")
from_email = st.sidebar.text_input("Gmail Address")
app_password = st.sidebar.text_input("Gmail App Password", type="password")
delay = st.sidebar.slider("Delay between emails (seconds)", 1, 10, 2)

# =========================
# SESSION STATE
# =========================
if "recipients" not in st.session_state:
    st.session_state.recipients = pd.DataFrame(
        columns=["Email", "Name", "Category"]
    )

# =========================
# TABS
# =========================
tab1, tab2, tab3, tab4 = st.tabs([
    "👥 Recipients",
    "✉️ Email Content",
    "📎 Attachments",
    "✅ Review & Send"
])

# =========================
# TAB 1 – RECIPIENTS
# =========================
with tab1:
    st.subheader("Upload Excel File")
    st.info("Excel must contain columns: **Email | Name** (Category is selected here)")

    upload_category = st.selectbox(
        "Select Category for Uploaded Excel",
        ["Student", "Industry Client"]
    )

    uploaded_file = st.file_uploader(
        "Upload Excel File",
        type=["xlsx", "xls","csv"]
    )

    if uploaded_file:
        df = extract_emails(uploaded_file, upload_category)
        st.session_state.recipients = pd.concat(
            [st.session_state.recipients, df]
        ).drop_duplicates("Email")

        st.success(f"Added {len(df)} {upload_category} emails")

    st.divider()

    st.subheader("Add Emails Manually")
    manual_emails = st.text_area(
        "Enter emails (one per line)",
        placeholder="example@gmail.com"
    )

    manual_category = st.selectbox(
        "Select Category",
        ["Student", "Industry Client"],
        key="manual_category"
    )

    if st.button("Add Manual Emails"):
        rows = []
        for email in manual_emails.splitlines():
            email = email.strip()
            if re.match(EMAIL_REGEX, email):
                rows.append({
                    "Email": email,
                    "Name": "User",
                    "Category": manual_category
                })

        if rows:
            st.session_state.recipients = pd.concat(
                [st.session_state.recipients, pd.DataFrame(rows)]
            ).drop_duplicates("Email")

            st.success(f"Added {len(rows)} emails")

    st.divider()

    st.subheader("Recipient Preview")
    st.dataframe(
        st.session_state.recipients,
        use_container_width=True
    )

# =========================
# TAB 2 – EMAIL CONTENT
# =========================
with tab2:
    st.subheader("Email Content")
    st.info("Select a template → auto-fill → edit freely")

    template_choice = st.selectbox(
        "Choose Email Template",
        list(TEMPLATES.keys())
    )

    subject = st.text_input(
        "Email Subject",
        value="Important Update"
    )

    body = st.text_area(
        "Email Body",
        value=TEMPLATES[template_choice],
        height=350
    )

    st.markdown("**Available placeholder:** `{Name}`")

# =========================
# TAB 3 – ATTACHMENTS
# =========================
with tab3:
    st.subheader("Attachments")
    st.info("Attachment will be sent to all recipients")

    attachment = st.file_uploader(
        "Upload Attachment",
        type=["pdf", "docx", "png", "jpg"]
    )

    attachment_path = None
    if attachment:
        temp_file = tempfile.NamedTemporaryFile(delete=False)
        temp_file.write(attachment.getvalue())
        attachment_path = temp_file.name
        temp_file.close()

        st.success(f"Attached: {attachment.name}")

# =========================
# TAB 4 – REVIEW & SEND
# =========================
with tab4:
    st.subheader("Review & Send")

    total = len(st.session_state.recipients)
    students = len(
        st.session_state.recipients[
            st.session_state.recipients["Category"] == "Student"
        ]
    )
    clients = total - students

    st.write(f"👨‍🎓 Students: {students}")
    st.write(f"💼 Industry Clients: {clients}")
    st.write(f"📎 Attachment: {attachment.name if attachment else 'None'}")

    confirm = st.checkbox("I confirm all details are correct")

    if st.button("🚀 Send Emails", type="primary") and confirm:
        if not from_email or not app_password:
            st.error("Please enter Gmail address and App Password")
        elif total == 0:
            st.error("No recipients added")
        else:
            progress = st.progress(0)
            status = st.empty()

            try:
                with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
                    server.starttls()
                    server.login(from_email, app_password)

                    for i, row in st.session_state.recipients.iterrows():
                        personalized_body = body.replace(
                            "{Name}",
                            row["Name"]
                        )

                        send_email(
                            server,
                            from_email,
                            row["Email"],
                            subject,
                            personalized_body,
                            attachment_path
                        )

                        progress.progress((i + 1) / total)
                        status.text(f"Sent to {row['Email']}")
                        time.sleep(delay)

                st.success("🎉 All emails sent successfully!")

            except Exception as e:
                st.error(f"Error: {e}")

            finally:
                if attachment_path and os.path.exists(attachment_path):
                    os.unlink(attachment_path)

st.caption("⚠️ Use Gmail App Password (Enable 2FA first)")
