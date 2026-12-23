<div align="center">
  <img src="vitalysis-cover.png" alt="Vitalysis, a Future Academy team graduation project" width="960">
</div>

# Vitalysis

Vitalysis is a final-year team project from Future Academy. It explores how a health-themed portal can bring a web front end, account and messaging screens, and experimental machine-learning features together. This is an academic prototype, not a medical device or a tool for clinical decisions.

[Project overview](#project-overview) · [Architecture](#architecture) · [Try the local preview](#try-the-local-preview) · [Limitations](#limitations) · [Credits](#credits)

## Project overview

<img src="vitalysis-portal.png" alt="Local screenshot of the Vitalysis landing page with its original illustrated logo and navigation" width="960">

*The original landing page rendered locally with the restored styles and artwork. This screenshot does not show a live service or working medical predictions.*

- **Web portal:** HTML, Bootstrap and custom CSS for the [landing page](index.html) and the [team page](about-us.html).
- **Accounts and messaging:** PHP views and JavaScript clients for registration, sign-in, the user directory and chat. The PHP handlers use MySQL; [`chatapp.sql`](chatapp.sql) is a schema-only setup with no imported accounts or messages.
- **Research code:** [Flask routes](main.py), [heart-disease form handling](heart.py) and [TensorFlow X-ray preprocessing and model inference code](model.py). These are separate experimental components; this repository does not establish accuracy, medical validity or a working deployment.

## Architecture

<img src="vitalysis-workflow.png" alt="Architecture map showing the web portal, PHP accounts and chat, MySQL data layer, and separate Python research scripts" width="780">

## Try the local preview

1. Download [`Vitalysis-organized-source.zip`](Vitalysis-organized-source.zip) and extract it. This is an organized review copy; it does not replace the original source history.
2. From the extracted `Vitalysis` directory, open `index.html` in a browser to view the restored static landing page. Opening it as a file does not start PHP or the research services.
3. For a local PHP review, use PHP with MySQLi and import `chatapp.sql` into an empty throwaway MySQL database. Configure the local database connections in `php/config.php` before using a local server. Use only synthetic test data. Do not expose this legacy application to the internet.

The archive restores `css/`, `javascript/`, `images/` and `php/`, separates PHP page views from same-named request handlers, and keeps the Python scripts in `research/`. It uses neutral avatar placeholders and omits unrelated legacy tooling and unverified account images. It does not bundle executable model artifacts.

## Limitations

The static landing page and its local assets were checked. The PHP and Flask services were not verified end to end. The Python source references HTML templates and a pneumonia model artifact that were not present in the reviewed upload, and the main Flask module needs repair before it can start. Files with model artifacts or health-themed labels are not evidence of training data coverage, accuracy or clinical validation. Do not load serialized models from sources you have not verified or use real health or account data with this prototype.

## Credits

A team graduation project from Future Academy. The [original team page](about-us.html) contains the project credits.
