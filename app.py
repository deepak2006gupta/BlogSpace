from flask import Flask, render_template, request, redirect, url_for, flash, g
from datetime import datetime
import sqlite3
import os

# Simple, student-friendly Flask blog app
app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-key")
app.config["DATABASE"] = os.environ.get("DATABASE", os.path.join(app.root_path, "blog.db"))


# Database Connection
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


# Create table if it doesn't exist
def init_db():
    db = get_db()
    schema = """
        CREATE TABLE IF NOT EXISTS posts(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
    """
    db.execute(schema)
    db.commit()


def current_timestamp():
    return datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")


@app.template_filter("format_date")
def format_date(value):
    try:
        parsed = datetime.strptime(value, "%Y-%m-%d %H:%M:%S")
        return parsed.strftime("%d %b %Y")
    except Exception:
        return value


@app.template_filter("excerpt")
def excerpt(value, limit=150):
    text = " ".join((value or "").split())
    if len(text) <= limit:
        return text
    return f"{text[:limit].rsplit(' ', 1)[0]}..."


@app.template_filter("nl2br")
def nl2br(value):
    lines = (value or "").splitlines()
    escaped = [line.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;") for line in lines]
    return "<br>".join(escaped)


# Get single post
def get_post(post_id):
    return get_db().execute(
        "SELECT * FROM posts WHERE id = ?",
        (post_id,)
    ).fetchone()


# Home Page
@app.route("/")
def index():

    query = request.args.get("q", "")

    db = get_db()

    if query:
        search = f"%{query}%"

        posts = db.execute("""
            SELECT * FROM posts
            WHERE title LIKE ?
            OR author LIKE ?
            OR content LIKE ?
            ORDER BY created_at DESC
        """, (search, search, search)).fetchall()

    else:
        posts = db.execute(
            "SELECT * FROM posts ORDER BY created_at DESC"
        ).fetchall()

    total_posts = db.execute(
        "SELECT COUNT(*) FROM posts"
    ).fetchone()[0]

    return render_template(
        "index.html",
        posts=posts,
        query=query,
        total_posts=total_posts
    )


# View Single Post
@app.route("/posts/<int:post_id>")
def detail(post_id):

    post = get_post(post_id)

    if not post:
        flash("Post not found!")
        return redirect(url_for("index"))

    return render_template("detail.html", post=post)


# Create Post
@app.route("/create", methods=["GET", "POST"])
def create():

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        content = request.form.get("content", "").strip()

        if not title or not author or not content:
            flash("All fields are required!", "danger")
            return render_template(
                "form.html",
                heading="Write a New Post",
                button_text="Publish Post",
                post=request.form,
            )

        now = current_timestamp()

        db = get_db()
        db.execute(
            """
            INSERT INTO posts
            (title, author, content, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?)
        """,
            (title, author, content, now, now),
        )
        db.commit()

        flash("Post created successfully!", "success")
        return redirect(url_for("index"))

    return render_template(
        "form.html",
        heading="Write a New Post",
        button_text="Publish Post",
        post={}
    )


# Edit Post
@app.route("/posts/<int:post_id>/edit", methods=["GET", "POST"])
def edit(post_id):

    post = get_post(post_id)

    if not post:
        flash("Post not found!")
        return redirect(url_for("index"))

    if request.method == "POST":

        title = request.form["title"]
        author = request.form["author"]
        content = request.form["content"]
        title = title.strip()
        author = author.strip()
        content = content.strip()

        if not title or not author or not content:
            flash("All fields are required!", "danger")
            return render_template(
                "form.html",
                heading="Edit Post",
                button_text="Save Changes",
                post=request.form,
            )

        db = get_db()
        db.execute(
            """
            UPDATE posts
            SET title = ?, author = ?, content = ?, updated_at = ?
            WHERE id = ?
        """,
            (
                title,
                author,
                content,
                current_timestamp(),
                post_id,
            ),
        )
        db.commit()

        flash("Post updated successfully!", "success")
        return redirect(url_for("detail", post_id=post_id))

    return render_template(
        "form.html",
        heading="Edit Post",
        button_text="Save Changes",
        post=post
    )


# Delete Post
@app.route("/posts/<int:post_id>/delete", methods=["POST"])
def delete(post_id):

    post = get_post(post_id)

    if not post:
        flash("Post not found!")
        return redirect(url_for("index"))

    db = get_db()

    db.execute(
        "DELETE FROM posts WHERE id = ?",
        (post_id,)
    )

    db.commit()

    flash("Post deleted successfully!")

    return redirect(url_for("index"))


if __name__ == "__main__":
    with app.app_context():
        init_db()

    # Bind explicitly to localhost for development
    app.run(host="127.0.0.1", port=5000, debug=True)


# Small health endpoint helpful during local testing
@app.route("/health")
def health():
    return "OK", 200