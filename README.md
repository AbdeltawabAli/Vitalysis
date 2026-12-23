<div align="center">
  <img src="docs/vitalysis-cover.png" alt="Vitalysis, a team graduation project" width="960">
</div>

# Vitalysis | Graduation Project

Vitalysis is **Abdeltawab Ali’s graduation project**, built with his team. It explores how a health-themed portal can bring a web front end, account and messaging screens, and experimental machine-learning features together. This is an academic prototype, not a medical device or a tool for clinical decisions.

[Project overview](#project-overview) · [Screenshots](#screenshots) · [Architecture](#architecture) · [Try the local preview](#try-the-local-preview) · [Limitations](#limitations) · [Credits](#credits)

## Project overview

<img src="docs/vitalysis-portal.png" alt="Local screenshot of the Vitalysis landing page with its original illustrated logo and navigation" width="960">

*The original landing page rendered locally with the restored styles and artwork. This screenshot does not show a live service or working medical predictions.*

- **Web portal:** HTML, Bootstrap and custom CSS for the [landing page](index.html) and the [team page](about-us.html).
- **Accounts and messaging:** PHP views and JavaScript clients for registration, sign-in, the user directory and chat. The PHP handlers use MySQL; [`chatapp.sql`](database/chatapp.sql) is a schema-only setup with no imported accounts or messages.
- **Research code:** [Flask routes](research/main.py), [heart-disease form handling](research/heart.py) and [TensorFlow X-ray preprocessing and model inference code](research/model.py). These are separate experimental components; this repository does not establish accuracy, medical validity or a working deployment.

## Screenshots

These are local browser captures of the project's own pages and templates. They show the interface before submission. No accounts, messages, patient data or prediction results are shown.

### DR Chat and login

**DR Chat** and **Login** both open the same PHP sign-in page. The source includes registration, a user directory and a one-to-one messaging interface. The chat and account flows require a configured MySQL database.

<img src="docs/screenshots/dr-chat-login.webp" alt="Vitalysis sign-in page with blank email and password fields and a Continue to Chat button" width="760">

### Chatbot

The original Flask template has a chat window, a welcome message and a text box. This screenshot shows the opening screen only; it does not verify responses or medical advice.

<img src="docs/screenshots/chatbot.webp" alt="Vitalysis chatbot opening screen with a welcome message and an empty message field" width="760">

### Pneumonia research screen

The interface prompts for a chest X-ray image for an experimental classifier. It is shown with no image selected, and the required pneumonia model weights are missing from this repository.

<img src="docs/screenshots/pneumonia-upload.webp" alt="Pneumonia research screen with an empty image chooser, a Check button and a lung illustration" width="760">

### Heart disease research screen

The form collects structured inputs such as age, resting blood pressure and cholesterol for the heart disease experiment. No values were entered and no prediction was run for this screenshot.

<img src="docs/screenshots/heart-form.webp" alt="Heart disease research form with numeric inputs, dropdowns and a Check button" width="760">

### Cancer research screen

The template shows an image chooser and a prediction button for a separate research experiment. The screenshot does not show an uploaded image or a result.

<img src="docs/screenshots/cancer-upload.webp" alt="Cancer research screen with an empty image chooser, a Predict button and a ribbon illustration" width="760">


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
| [`docs/`](docs/) | Project cover, architecture diagram and locally rendered screenshots. |

## Limitations

The static landing page, PHP sign-in screen and Flask front-end templates were rendered locally. The Flask templates, front-end assets and dependency list were recovered from the project archive, and the Python files pass syntax checks. The damaged archive did not yield the required `Pneumonia2.h5` weights or three alternative weights. The PHP and Flask services were not verified end to end. Do not load unverified serialized models or use real health or account data with this prototype. Model artifacts and health-themed labels are not evidence of clinical validation.

## Credits

Abdeltawab Ali and the Vitalysis graduation project team. The [original team page](about-us.html) contains the project credits.
