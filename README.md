<div align="center">
  <img src="docs/vitalysis-cover.png" alt="Vitalysis, a Future Academy team graduation project" width="960">
</div>

# Vitalysis

Vitalysis is **Abdeltawab Ali’s graduation project**, built with his team at Future Academy. It explores how a health-themed portal can bring a web front end, account and messaging screens, and experimental machine-learning features together. This is an academic prototype, not a medical device or a tool for clinical decisions.

[Project overview](#project-overview) · [Architecture](#architecture) · [Try the local preview](#try-the-local-preview) · [Limitations](#limitations) · [Credits](#credits)

## Project overview

<img src="docs/vitalysis-portal.png" alt="Local screenshot of the Vitalysis landing page with its original illustrated logo and navigation" width="960">

*The original landing page rendered locally with the restored styles and artwork. This screenshot does not show a live service or working medical predictions.*

- **Web portal:** HTML, Bootstrap and custom CSS for the [landing page](index.html) and the [team page](about-us.html).
- **Accounts and messaging:** PHP views and JavaScript clients for registration, sign-in, the user directory and chat. The PHP handlers use MySQL; [`chatapp.sql`](database/chatapp.sql) is a schema-only setup with no imported accounts or messages.
- **Research code:** [Flask routes](research/main.py), [heart-disease form handling](research/heart.py) and [TensorFlow X-ray preprocessing and model inference code](research/model.py). These are separate experimental components; this repository does not establish accuracy, medical validity or a working deployment.

## Architecture

<img src="docs/vitalysis-workflow.png" alt="Architecture map showing the web portal, PHP accounts and chat, MySQL data layer, and separate Python research scripts" width="780">

## Try the local preview

1. Clone the repository, or download GitHub's ZIP from the **Code** menu. The organized source is in the repository itself.
2. Open [`index.html`](index.html) in a browser to view the static landing page. Opening it as a file does not start PHP or the research services.
3. For a local PHP review, import [`database/chatapp.sql`](database/chatapp.sql) into an empty throwaway MySQL database. Set `VITALYSIS_DB_USER` and `VITALYSIS_DB_PASSWORD` for that database, plus `VITALYSIS_DB_HOST` or `VITALYSIS_DB_NAME` if different from `127.0.0.1` and `chatapp`. With PHP and MySQLi available, run `php -S 127.0.0.1:8000` from the repository root. Use only synthetic test data. Do not expose this legacy application to the internet.

| Location | Contents |
| --- | --- |
| [`php/`](php/) | Account and chat handlers. Page views are in [`php/views/`](php/views/). |
| [`css/`](css/), [`javascript/`](javascript/), [`images/`](images/) | Styles, browser scripts and project artwork. |
| [`database/`](database/) | MySQL schema only, with no accounts or messages. |
| [`research/`](research/), [`research/models/`](research/models/) | Python experiments, recovered Flask templates and static assets, and the two model files that could be matched to the Drive archive. |
| [`legacy/`](legacy/) | Admin source and legacy utility retained for review only. |
| [`docs/`](docs/) | Project cover, architecture diagram and landing-page screenshot. |

## Limitations

The static landing page and local assets were checked. The Flask templates, front-end assets and dependency list were recovered from the project archive, and the Python files pass syntax checks. The damaged archive did not yield the required `Pneumonia2.h5` weights or three alternative weights. The PHP and Flask services were not verified end to end. Do not load unverified serialized models or use real health or account data with this prototype. Model artifacts and health-themed labels are not evidence of clinical validation.

## Credits

Abdeltawab Ali and the Vitalysis graduation project team at Future Academy. The [original team page](about-us.html) contains the project credits.
