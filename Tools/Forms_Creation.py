import msal
import requests

# ============================
# CONFIG
# ============================

CLIENT_ID = "YOUR_CLIENT_ID"
TENANT_ID = "YOUR_TENANT_ID"

FORMS_API = "https://forms.office.com/formapi/api"

# ============================
# AUTHENTICATION
# ============================

def get_forms_token():
    app = msal.PublicClientApplication(
        CLIENT_ID,
        authority=f"https://login.microsoftonline.com/{TENANT_ID}"
    )

    result = app.acquire_token_interactive(
        scopes=["https://forms.office.com/.default"]
    )

    if "access_token" not in result:
        raise Exception(result)

    print("✅ Logged in")
    return result["access_token"]


# ============================
# CREATE FORM
# ============================

def create_form(token, title):

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }

    payload = {
        "title": title,
        "description": "Test form created from Python",
        "settings": {
            "isAnonymous": True
        }
    }

    r = requests.post(
        f"{FORMS_API}/forms",
        headers=headers,
        json=payload
    )

    r.raise_for_status()

    form_id = r.json()["id"]

    print("✅ Form created")
    print("Form ID:", form_id)

    return form_id


# ============================
# ADD QUESTION
# ============================

def add_question(token, form_id):

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }

    payload = {
        "type": "Question.Choice",
        "title": "How good is this script?",
        "required": True,
        "choices": [
            {"description": "Amazing"},
            {"description": "Good"},
            {"description": "Meh"}
        ]
    }

    r = requests.post(
        f"{FORMS_API}/forms('{form_id}')/questions",
        headers=headers,
        json=payload
    )

    r.raise_for_status()

    print("✅ Question added")


# ============================
# MAIN
# ============================

def main():

    token = get_forms_token()

    form_id = create_form(token, "Python Test Form")

    add_question(token, form_id)

    print()
    print("Form URL:")
    print(f"https://forms.office.com/Pages/ResponsePage.aspx?id={form_id}")


if __name__ == "__main__":
    main()