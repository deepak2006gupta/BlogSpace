# BlogSpace - Flask Blog Website

BlogSpace is a minor project blogging platform where users can create, read, update, and delete blog posts. It uses Flask for the backend, SQLite for storage, and Bootstrap for the frontend.

## Features

- View all blog posts
- Search posts by title, author, or content
- Read a single post in detail
- Create new posts
- Edit existing posts
- Delete posts
- Responsive Bootstrap layout
- SQLite database created automatically

## Tech Stack

- Python
- Flask
- SQLite
- Bootstrap 5
- HTML and CSS

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the Flask app:

```bash
python app.py
```

Open the app in your browser:

```text
http://127.0.0.1:5000/
```

## Project Structure

```text
BlogWeb/
  app.py
  requirements.txt
  README.md
  static/
    style.css
  templates/
    base.html
    index.html
    detail.html
    form.html
```
