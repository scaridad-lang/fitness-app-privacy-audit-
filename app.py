from flask import Flask, render_template, request
from app_data import APP_DATA

app = Flask(__name__)


CATEGORY_NAMES = {
    "location": "Location Data",
    "activity": "Activity Data",
    "personal_data": "Personal Data",
    "third_party_sharing": "Third-Party Sharing",
    "data_retention": "Data Retention",
    "user_control": "User Control"
}


def analyze_app(app_key):

    app_info = APP_DATA[app_key]

    categories = []
    total_risk = 0

    for key, display_name in CATEGORY_NAMES.items():

        category = app_info[key]

        total_risk += category["score"]

        categories.append({
            "name": display_name,
            "score": category["score"],
            "evidence": category["evidence"],
            "reason": category["reason"],
            "source": category["source"]
        })

    risk_score = round((total_risk / 18) * 10, 1)

    return {
        "name": app_info["name"],
        "risk_score": risk_score,
        "categories": categories
    }


def analyze_policy_locally(policy_text):

    """
    Temporary local analyzer.

    This does NOT use the OpenAI API.
    It is only being used so the interface
    can be tested before API access is available.
    """

    text = policy_text.lower()

    categories = []

    # Location
    if any(word in text for word in [
        "location",
        "gps",
        "geolocation",
        "precise location"
    ]):
        location_score = 3
        location_evidence = (
            "The policy text contains references to "
            "location or geolocation information."
        )
    else:
        location_score = 0
        location_evidence = (
            "No clear location-data reference was detected "
            "in the supplied text."
        )

    categories.append({
        "name": "Location Data",
        "score": location_score,
        "evidence": location_evidence,
        "reason": (
            "Location information can potentially reveal "
            "routes, frequently visited places, and routines."
        ),
        "source": ""
    })


    # Activity
    if any(word in text for word in [
        "activity",
        "workout",
        "exercise",
        "fitness",
        "running",
        "training"
    ]):
        activity_score = 3
        activity_evidence = (
            "The policy text contains references to "
            "fitness or activity information."
        )
    else:
        activity_score = 0
        activity_evidence = (
            "No clear activity-data reference was detected."
        )

    categories.append({
        "name": "Activity Data",
        "score": activity_score,
        "evidence": activity_evidence,
        "reason": (
            "Repeated activity information can reveal "
            "exercise habits, routines, and behavior."
        ),
        "source": ""
    })


    # Personal data
    if any(word in text for word in [
        "name",
        "email",
        "phone",
        "personal information",
        "date of birth"
    ]):
        personal_score = 2
        personal_evidence = (
            "The policy text contains references to "
            "personal information."
        )
    else:
        personal_score = 0
        personal_evidence = (
            "No clear personal-data reference was detected."
        )

    categories.append({
        "name": "Personal Data",
        "score": personal_score,
        "evidence": personal_evidence,
        "reason": (
            "Personal information can become more sensitive "
            "when combined with activity and location data."
        ),
        "source": ""
    })


    # Third-party sharing
    if any(word in text for word in [
        "third party",
        "third-party",
        "partners",
        "service providers",
        "vendors",
        "advertising"
    ]):
        third_party_score = 3
        third_party_evidence = (
            "The policy text contains references to "
            "third parties, partners, or service providers."
        )
    else:
        third_party_score = 0
        third_party_evidence = (
            "No clear third-party sharing reference was detected."
        )

    categories.append({
        "name": "Third-Party Sharing",
        "score": third_party_score,
        "evidence": third_party_evidence,
        "reason": (
            "Third-party processing can increase the number "
            "of organizations that may handle user information."
        ),
        "source": ""
    })


    # Data retention
    if any(word in text for word in [
        "retain",
        "retention",
        "stored",
        "storage",
        "delete",
        "deletion"
    ]):
        retention_score = 2
        retention_evidence = (
            "The policy text contains references to "
            "data storage, retention, or deletion."
        )
    else:
        retention_score = 0
        retention_evidence = (
            "No clear retention reference was detected."
        )

    categories.append({
        "name": "Data Retention",
        "score": retention_score,
        "evidence": retention_evidence,
        "reason": (
            "Information retained over time may increase "
            "potential exposure if an account or database "
            "is compromised."
        ),
        "source": ""
    })


    # User control
    if any(word in text for word in [
        "privacy settings",
        "settings",
        "opt out",
        "opt-out",
        "access your data",
        "delete your data",
        "request deletion"
    ]):
        control_score = 1
        control_evidence = (
            "The policy text contains references to "
            "privacy controls or user data rights."
        )
    else:
        control_score = 3
        control_evidence = (
            "No clear privacy-control mechanism was detected "
            "in the supplied text."
        )

    categories.append({
        "name": "User Control",
        "score": control_score,
        "evidence": control_evidence,
        "reason": (
            "Greater user control can reduce potential "
            "privacy risk."
        ),
        "source": ""
    })


    total_risk = sum(
        category["score"]
        for category in categories
    )

    risk_score = round((total_risk / 18) * 10, 1)


    return {
        "name": "Policy Analysis",
        "risk_score": risk_score,
        "categories": categories
    }


@app.route("/", methods=["GET", "POST"])
def home():

    app_name = None
    risk_score = None
    categories = []

    app_not_found = False
    searched_app = None

    comparison = False
    app1 = None
    app2 = None

    policy_result = None
    policy_submitted = False

    if request.method == "POST":

        searched_app = request.form.get(
            "app_name", ""
        ).strip()

        app_key = searched_app.lower()

        if app_key in APP_DATA:

            result = analyze_app(app_key)

            app_name = result["name"]
            risk_score = result["risk_score"]
            categories = result["categories"]

        else:

            app_not_found = True


    return render_template(
        "index.html",
        app_name=app_name,
        risk_score=risk_score,
        categories=categories,
        app_not_found=app_not_found,
        searched_app=searched_app,
        comparison=comparison,
        app1=app1,
        app2=app2,
        policy_result=policy_result,
        policy_submitted=policy_submitted
    )


@app.route("/analyze-policy", methods=["POST"])
def analyze_policy():

    policy_text = request.form.get(
        "policy_text", ""
    ).strip()

    policy_submitted = True

    if not policy_text:

        return render_template(
            "index.html",
            app_name=None,
            risk_score=None,
            categories=[],
            app_not_found=False,
            searched_app=None,
            comparison=False,
            app1=None,
            app2=None,
            policy_result=None,
            policy_submitted=True
        )


    policy_result = analyze_policy_locally(
        policy_text
    )


    return render_template(
        "index.html",
        app_name=None,
        risk_score=None,
        categories=[],
        app_not_found=False,
        searched_app=None,
        comparison=False,
        app1=None,
        app2=None,
        policy_result=policy_result,
        policy_submitted=True
    )


@app.route("/compare", methods=["POST"])
def compare():

    selected_app1 = request.form.get(
        "app1", ""
    ).strip().lower()

    selected_app2 = request.form.get(
        "app2", ""
    ).strip().lower()


    if (
        selected_app1 not in APP_DATA
        or selected_app2 not in APP_DATA
    ):

        return render_template(
            "index.html",
            app_name=None,
            risk_score=None,
            categories=[],
            app_not_found=False,
            searched_app=None,
            comparison=False,
            app1=None,
            app2=None,
            policy_result=None,
            policy_submitted=False
        )


    result1 = analyze_app(selected_app1)
    result2 = analyze_app(selected_app2)


    return render_template(
        "index.html",
        app_name=None,
        risk_score=None,
        categories=[],
        app_not_found=False,
        searched_app=None,
        comparison=True,
        app1=result1,
        app2=result2,
        policy_result=None,
        policy_submitted=False
    )


if __name__ == "__main__":
    app.run(debug=True)