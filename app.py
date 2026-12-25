import os
from urllib.parse import urlsplit

from flask import Flask, jsonify, render_template

app = Flask(__name__)
GROUPS = (
    ("Registration & Lookup", (
        ("Voter registration", "UDA_VOTER_REGISTRATION_URL"),
        ("Aspirant registration", "UDA_ASPIRANT_REGISTRATION_URL"),
        ("Aspirant agent assignment", "UDA_AGENT_ASSIGNMENT_URL"),
        ("Registered aspirants", "UDA_ASPIRANT_LIST_URL"),
        ("Voter polling centre lookup", "UDA_POLLING_CENTRE_LOOKUP_URL"),
    )),
    ("Polling Terminals", (
        ("ID to serial number lookup", "UDA_SERIAL_LOOKUP_URL"),
        ("Entrance verification", "UDA_VERIFICATION_URL"),
        ("Voting terminal", "UDA_VOTING_URL"),
        ("Terminal licences", "UDA_TERMINAL_LICENCES_URL"),
    )),
    ("Results Dashboards", (
        ("Governor", "UDA_GOVERNOR_RESULTS_URL"),
        ("Senator", "UDA_SENATOR_RESULTS_URL"),
        ("Women Representative", "UDA_WOMEN_REP_RESULTS_URL"),
        ("MNA", "UDA_MNA_RESULTS_URL"),
        ("MCA", "UDA_MCA_RESULTS_URL"),
    )),
    ("Shared Presidential Process", (
        ("Presidential registration", "SHARED_PRESIDENTIAL_REGISTRATION_URL"),
        ("Presidential polling", "SHARED_PRESIDENTIAL_POLLING_URL"),
        ("Presidential results", "SHARED_PRESIDENTIAL_RESULTS_URL"),
    )),
)


DEFAULT_SERVICE_URLS = {
    'UDA_AGENT_ASSIGNMENT_URL': 'https://candidate-registration-system.onrender.com/uda/candidate-access?next=agents',
    'UDA_ASPIRANT_LIST_URL': 'https://candidate-registration-system.onrender.com/uda/candidate-applicants/login',
    'UDA_VOTER_REGISTRATION_URL': 'https://uda-voting-system.onrender.com/membership',
    'UDA_VERIFICATION_URL': 'https://uda-verification-system.onrender.com/login',
    'UDA_VOTING_URL': 'https://uda-voting-system.onrender.com/terminal-login',
    'UDA_TERMINAL_LICENCES_URL': 'https://uda-voting-system.onrender.com/stream-licences/',
    'UDA_SERIAL_LOOKUP_URL': 'https://uda-voting-system.onrender.com/id-serial-lookup',
    'UDA_ASPIRANT_REGISTRATION_URL': 'https://candidate-registration-system.onrender.com/uda/candidate/register',
    'UDA_GOVERNOR_RESULTS_URL': 'https://gubernatorial-simulation-results.onrender.com/?party_code=UDA',
    'UDA_SENATOR_RESULTS_URL': 'https://senatorial-results-dashboard.onrender.com/?party_code=UDA',
    'UDA_WOMEN_REP_RESULTS_URL': 'https://women-rep-results-dashboard.onrender.com/?party_code=UDA',
    'UDA_MNA_RESULTS_URL': 'https://member-of-na-results-dashboard.onrender.com/?party_code=UDA',
    'UDA_MCA_RESULTS_URL': 'https://member-of-ca-results-dashboard.onrender.com/?party_code=UDA',
}


def configured_url(name):
    raw = os.environ.get(name, DEFAULT_SERVICE_URLS.get(name, "")).strip()
    if not raw or any(c.isspace() or c == "\\" for c in raw):
        return None
    try:
        url = urlsplit(raw)
        if url.scheme == "https" and url.hostname and url.username is None and url.password is None:
            return raw
    except ValueError:
        return None
    return None


@app.get("/")
@app.get("/navigation")
def navigation():
    groups = [(title, [(label, configured_url(key)) for label, key in entries])
              for title, entries in GROUPS]
    return render_template("navigation.html", groups=groups)


@app.get("/manifest.webmanifest")
def manifest():
    response = jsonify(name="UDA 2027 Nominations", short_name="UDA Nominations",
                       start_url="/", scope="/", display="standalone",
                       background_color="#f5f7ed", theme_color="#16482e",
                       icons=[{"src": "/static/icon.png", "sizes": "192x192", "type": "image/png"},
                              {"src": "/static/icon-large.png", "sizes": "512x512", "type": "image/png"}])
    response.mimetype = "application/manifest+json"
    return response
