# UDA 2027 Nominations launcher

Deploy as a separate Python web service using `pip install -r requirements.txt`
and `gunicorn --bind 0.0.0.0:$PORT app:app`. The root URL is the main navigation.
The web app includes an install manifest for supported browsers. It requires
network access for all nomination services.

Set the HTTPS URL variables listed in GROUPS in app.py. Configure only service
endpoints verified to enforce UDA scope on the server. Keep the SHARED_PRESIDENTIAL
variables unset until the shared presidential workflow is confirmed. Missing
or invalid URLs display an unavailable entry. There are no ODM fallback URLs.

## Production dependencies

The launcher does not perform registration, authorization, voting, or tallying.
Only enable links when the destination and its back-navigation links have been
verified. The existing shared party switch is unsuitable for simultaneously
running separate UDA and ODM workflows.

Before opening registration and polls, both parties' write paths need shared
duplicate enforcement. Use the same normalized National ID and election-cycle
identifier on both systems. Enforce a uniqueness constraint across parties for
aspirant applications. Reconcile and backfill existing applications before
activating the constraint. For voting, keep a shared participation record
separate from ballot selections and atomically prevent cross-party issuance
through both the paper and electronic entry points. Preserve the existing
authorization and ballot secrecy rules. Confirm how the separate shared
presidential process interacts with these participation records before release.
